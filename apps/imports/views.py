from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet

from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiTypes

from .serializers import ExcelImportSerializer, IdempotencyKeySerializer
from .services.import_service import ImportService

from apps.imports.models import ImportBatch
from apps.imports.serializers import ImportBatchSerializer

from apps.imports.exceptions import IdempotencyConflictError


class ExcelImportView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    @extend_schema(
        summary='Загрузка Excel-файла',
        description='Загрузка Excel-файла с данными заказов для последующего импорта.',
        request=ExcelImportSerializer,
        responses={
            200: None,
            202: None,
            400: None,
            409: None,
        },
        parameters=[
            OpenApiParameter(
                name='Idempotency-Key',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.HEADER,
                required=True,
                description=(
                    'Уникальный ключ длиной до 255 символов. Повторный '
                    'запрос с тем же ключом и файлом не создаёт новый импорт.'
                ),
            ),
        ],
    )
    def post(self, request):
        key_serializer = IdempotencyKeySerializer(data={
            "idempotency_key": request.headers.get("Idempotency-Key"),
        })
        key_serializer.is_valid(raise_exception=True)
        idempotency_key = key_serializer.validated_data["idempotency_key"]

        serializer = ExcelImportSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            batch, created = ImportService.create_import(
                file=serializer.validated_data['file'],
                idempotency_key=idempotency_key,
            )
        except IdempotencyConflictError as exc:
            return Response(
                {'error': str(exc)},
                status=status.HTTP_409_CONFLICT,
            )

        response_status = (
            status.HTTP_202_ACCEPTED
            if created
            else status.HTTP_200_OK
        )

        return Response(
            {
                'message': 'File uploaded successfully.',
                'batch_id': str(batch.id),
                'status': batch.status,
            },
            response_status,
        )


class ImportBatchViewSet(ReadOnlyModelViewSet):
    @extend_schema(
        operation_id="imports_batches_list",
        summary="Список импортов",
        description="Возвращает список всех заданий импорта Excel-файлов.",
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @extend_schema(
        operation_id="imports_batches_retrieve",
        summary="Карточка импорта",
        description="Возвращает данные задания импорта по его идентификатору.",
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    queryset = ImportBatch.objects.all()
    serializer_class = ImportBatchSerializer
