from rest_framework import serializers
from .models import Book
from datetime import date


class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'
        read_only_fields = ['created_at']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than 0."
            )
        return value

    def validate_published_year(self, value):
        if value > date.today().year:
            raise serializers.ValidationError(
                "Published year cannot be in the future."
            )
        return value