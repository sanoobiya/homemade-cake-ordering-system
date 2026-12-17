from django.shortcuts import render
from rest_framework import generics, permissions
from orders.models import Order
from orders.serializers import OrderSerializer,OrderStatusSerializer
from rest_framework.permissions import BasePermission,IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
# Customer can place an order
class OrderCreateView(generics.CreateAPIView):

    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):

        cake = serializer.validated_data['cake']
        quantity = serializer.validated_data['quantity']

        total_price = cake.price * quantity

        serializer.save(
            customer=self.request.user,
            total_price=total_price
        )


# Customer can view their own orders
class MyOrdersView(generics.ListAPIView):

    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        return Order.objects.filter(
            customer=self.request.user
        )


# Admin Permission
class IsAdminUser(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated and
            request.user.role == 'admin'
        )


# Admin can view all orders
class AllOrdersView(generics.ListAPIView):

    queryset = Order.objects.all().order_by('-created_at')
    serializer_class = OrderSerializer
    permission_classes = [IsAdminUser]


# Admin can update order status
class UpdateOrderStatusView(generics.UpdateAPIView):

    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializer
    permission_classes = [IsAdminUser]

    http_method_names = ['patch']

# Customer Order Cancellation view
class CustomerCancelOrderView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        if request.user.role != 'customer':
            return Response(
                {"message": "Customer access required"},
                status=status.HTTP_403_FORBIDDEN
            )

        order = Order.objects.filter(
            id=pk,
            customer=request.user
        ).first()

        if order is None:
            return Response(
                {"message": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if order.status not in ['pending', 'confirmed']:
            return Response(
                {"message": "This order cannot be cancelled"},
                status=status.HTTP_400_BAD_REQUEST
            )

        order.status = 'cancelled'
        order.save()

        # Update customization request if it is a customized order
        if order.customization:
            order.customization.status = 'cancelled'
            order.customization.save()

        return Response(
            {
                "message": "Order cancelled successfully",
                "order_id": order.id,
                "status": order.status
            },
            status=status.HTTP_200_OK
        )
