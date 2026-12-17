from django.shortcuts import render
from rest_framework import generics, permissions
from customizations.models import CustomizationRequest
from customizations.serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from orders.models import Order

# Create your views here.

class CustomizationRequestCreateView(generics.CreateAPIView):

    serializer_class = CustomizationRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)


class CancelCustomizationRequestView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        if request.user.role != 'customer':
            return Response(
                {"message": "Customer access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        customization = CustomizationRequest.objects.filter(
            id=pk,
            customer=request.user
        ).first()

        if customization is None:
            return Response(
                {"message": "Customization request not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if customization.status != 'pending':
            return Response(
                {"message": "Only pending requests can be cancelled"},
                status=status.HTTP_400_BAD_REQUEST
            )

        customization.status = 'cancelled'
        customization.save()

        return Response({
            "message": "Customization request cancelled successfully",
            "id": customization.id,
            "status": customization.status
        })

        
class AdminCustomizationListView(generics.ListAPIView):

    serializer_class = CustomizationRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        if self.request.user.role == 'admin':
            return CustomizationRequest.objects.all()

        return CustomizationRequest.objects.none()


class AdminQuotationView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):

        if request.user.role != 'admin':
            return Response(
                {"message": "Admin access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        customization = CustomizationRequest.objects.filter(
            id=pk
        ).first()

        if customization is None:
            return Response(
                {"message": "Customization request not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if customization.status != 'pending':
            return Response(
                {"message": "Quotation cannot be provided for this request"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = QuotationSerializer(data=request.data)

        if serializer.is_valid():

            customization.quoted_price = serializer.validated_data['quoted_price']

            customization.status = 'quoted'

            customization.save()

            return Response({
                "message": "Quotation provided successfully",
                "id": customization.id,
                "quoted_price": customization.quoted_price,
                "status": customization.status
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# Create Customer Response View
class CustomerQuotationResponseView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        if request.user.role != 'customer':
            return Response(
                {"message": "Customer access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        customization = CustomizationRequest.objects.filter(
            id=pk,
            customer=request.user
        ).first()

        if customization is None:
            return Response(
                {"message": "Customization request not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if customization.status != 'quoted':
            return Response(
                {"message": "No quotation available for this request"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = CustomizationResponseSerializer(
            data=request.data
        )

        if serializer.is_valid():

            action = serializer.validated_data['action']

            if action == 'accepted':

                delivery_date = request.data.get('delivery_date')
                delivery_address = request.data.get('delivery_address')

                if not delivery_date or not delivery_address:
                    return Response(
                        {
                            "message": "Delivery date and address are required"
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if not customization.quoted_price:
                    return Response(
                        {"message": "Quotation price is missing"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                order = Order.objects.create(
                    customer=request.user,
                    customization=customization,
                    cake=None,
                    quantity=1,
                    total_price=customization.quoted_price,
                    delivery_date=delivery_date,
                    delivery_address=delivery_address,
                    status='confirmed'
                )

                customization.status = 'accepted'
                customization.save()

                return Response(
                    {
                        "message": "Quotation accepted and order confirmed successfully",
                        "order_id": order.id,
                        "total_price": order.total_price,
                        "order_status": order.status
                    },
                    status=status.HTTP_201_CREATED
                )

            customization.status = action
            customization.save()

            return Response(
                {
                    "message": "Quotation rejected successfully",
                    "id": customization.id,
                    "status": customization.status
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
