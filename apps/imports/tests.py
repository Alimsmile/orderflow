from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase
from openpyxl import Workbook

from apps.imports.services.excel_parser import parse_excel
from apps.imports.services.validators import validate_columns, validate_rows


HEADERS = [
    "order_id",
    "order_date",
    "customer_id",
    "customer_name",
    "product_sku",
    "product_name",
    "category_id",
    "category_name",
    "quantity",
    "price",
]


def make_excel(rows):
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(HEADERS)
    for row in rows:
        sheet.append(row)

    content = BytesIO()
    workbook.save(content)
    workbook.close()
    return SimpleUploadedFile(
        "orders.xlsx",
        content.getvalue(),
        content_type=(
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        ),
    )


class ExcelParserTests(SimpleTestCase):
    def test_normalizes_headers_and_skips_empty_rows(self):
        excel_file = make_excel([
            [1, "2025-01-15", 2, "Иван", "SKU-1", "Товар", 3, "Категория", 2, 10],
            [None] * len(HEADERS),
        ])

        headers, rows = parse_excel(excel_file)

        self.assertEqual(headers, HEADERS)
        expected_row = dict(zip(
            HEADERS,
            [1, "2025-01-15", 2, "Иван", "SKU-1", "Товар", 3, "Категория", 2, 10],
        ))
        self.assertEqual(rows, [(2, expected_row)])

    def test_rejects_non_excel_content(self):
        invalid_file = SimpleUploadedFile("orders.xlsx", b"not an xlsx")

        with self.assertRaisesRegex(ValueError, "Не удалось прочитать Excel-файл"):
            parse_excel(invalid_file)


class ImportValidationTests(SimpleTestCase):
    def test_accepts_required_columns_and_valid_rows(self):
        validate_columns(HEADERS)
        validate_rows([
            (2, {
                "order_id": 1,
                "order_date": "15.01.2025",
                "customer_id": "2",
                "customer_name": " Иван ",
                "product_sku": "SKU-1",
                "product_name": "Товар",
                "category_id": 3,
                "category_name": "Категория",
                "quantity": 2,
                "price": 10.5,
            }),
        ])

    def test_reports_missing_columns(self):
        with self.assertRaisesRegex(
            ValueError,
            "Отсутствуют обязательные колонки",
        ):
            validate_columns(HEADERS[:-1])

    def test_reports_invalid_values_with_excel_row_number(self):
        row = dict.fromkeys(HEADERS, "ok")
        row.update({"order_id": 0, "quantity": 1.5})

        with self.assertRaises(ValueError) as context:
            validate_rows([(7, row)])

        self.assertIn("Строка 7: поле 'order_id'", str(context.exception))
        self.assertIn("Строка 7: поле 'quantity'", str(context.exception))

    def test_rejects_duplicate_columns(self):
        with self.assertRaisesRegex(
            ValueError,
            "дублирующиеся колонки",
        ):
            validate_columns(HEADERS + ["order_id"])

    def test_rejects_empty_data(self):
        with self.assertRaisesRegex(ValueError, "не содержит данных"):
            validate_rows([])
