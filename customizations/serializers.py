from rest_framework import serializers
from .models import CustomizationRequest


class CustomizationRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomizationRequest
        fields = '__all__'
        read_only_fields = ['customer', 'status', 'quoted_price', 'created_at']


class QuotationSerializer(serializers.Serializer):

    quoted_price = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        min_value=0.01
    )


class CustomizationResponseSerializer(serializers.Serializer):

    action = serializers.ChoiceField(
        choices=['accepted', 'rejected']
    )