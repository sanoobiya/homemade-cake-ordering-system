from rest_framework import serializers
from .models import Order
from customizations.models import CustomizationRequest


class CustomizationDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomizationRequest
        fields = [
            'flavour',
            'weight',
            'size',
            'description',
            'reference_image'
        ]
        

class OrderSerializer(serializers.ModelSerializer):
      customization_details = CustomizationDetailsSerializer(
        source='customization',
        read_only=True
    )


      class Meta:
        model = Order
        fields = '__all__'

        read_only_fields = [
            'customer',
            'total_price',
            'status',
            'created_at'
        ]


class OrderStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = ['status']


