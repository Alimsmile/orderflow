from django.db.models import (
    Count,
    DecimalField,
    ExpressionWrapper,
    F,
    Sum,
    QuerySet
)

from apps.orders.models import Order, OrderItem


MONEY_FIELD = DecimalField(max_digits=20, decimal_places=2)

ITEM_SUBTOTAL = ExpressionWrapper(
    F("quantity") * F("price"),
    output_field=MONEY_FIELD,
)


def get_summary() -> dict:
    order_stats = Order.objects.aggregate(
        total_orders=Count("id"),
        total_customers=Count("customer", distinct=True),
        total_amount=Sum("total_amount"),
    )

    item_stats = OrderItem.objects.aggregate(
        total_quantity=Sum("quantity"),
        total_products=Count("product", distinct=True),
    )

    return {
        "total_orders": order_stats["total_orders"],
        "total_customers": order_stats["total_customers"],
        "total_products": item_stats["total_products"],
        "total_amount": order_stats["total_amount"] or 0,
        "total_quantity": item_stats["total_quantity"] or 0,
    }


def get_top_products(limit: int = 10) -> QuerySet:
    return (
        OrderItem.objects
        .values(
            "product_id",
            product_sku=F("product__sku"),
            product_name=F("product__name"),
        )
        .annotate(
            total_quantity=Sum("quantity"),
            total_amount=Sum(ITEM_SUBTOTAL),
        )
        .order_by("-total_quantity", "product_id")[:limit]
    )


def get_category_report() -> QuerySet:
    return (
        OrderItem.objects
        .values(
            category_id=F("product__category_id"),
            category_name=F("product__category__name"),
        )
        .annotate(
            total_quantity=Sum("quantity"),
            total_amount=Sum(ITEM_SUBTOTAL),
            total_products=Count("product", distinct=True),
        )
        .order_by("-total_amount")
    )