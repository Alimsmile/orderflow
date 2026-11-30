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


class ImportBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImportBatch
        fields = "__all__"