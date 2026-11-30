from rest_framework import serializers

from openpyxl import load_workbook

from apps.imports.models import ImportBatch


class ExcelImportSerializer(serializers.Serializer):
    file = serializers.FileField()

    MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB

    def validate_file(self, value):
        if not value.name.lower().endswith('.xlsx'):
            raise serializers.ValidationError(
                'Only .xlsx files are supported.'
            )

        if value.size > self.MAX_FILE_SIZE:
            raise serializers.ValidationError(
                "File size must not exceed 20 MB."
            )

        try:
            workbook = load_workbook(
                value,
                read_only=True,
                data_only=True,
            )
            workbook.close()
            value.seek(0)

        except Exception:
            raise serializers.ValidationError(
                'Invalid Excel file.'
            )

        return value


class IdempotencyKeySerializer(serializers.Serializer):
    idempotency_key = serializers.CharField(
        max_length=255,
        allow_blank=False,
        trim_whitespace=True,
    )


class ImportBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImportBatch
        fields = (
            "id",
            "file_name",
            "status",
            "total_rows",
            "imported_rows",
            "created_at",
            "updated_at",
            "completed_at",
        )
