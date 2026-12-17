from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.contrib.auth import get_user_model
from cakes.models import Cake
from orders.models import Order
from reviews.models import Review

# Create your views here.

User = get_user_model()


class DashboardStatisticsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'admin':
            return Response(
                {"message": "Only admin can access dashboard."},
                status=status.HTTP_403_FORBIDDEN
            )

        total_cakes = Cake.objects.count()

        total_customers = User.objects.filter(
            role='customer'
        ).count()

        total_orders = Order.objects.count()

        total_reviews = Review.objects.count()

        pending_orders = Order.objects.filter(
            status='pending'
        ).count()

        confirmed_orders = Order.objects.filter(
            status='confirmed'
        ).count()

        preparing_orders = Order.objects.filter(
            status='preparing'
        ).count()

        delivered_orders = Order.objects.filter(
            status='delivered'
        ).count()

        cancelled_orders = Order.objects.filter(
            status='cancelled'
        ).count()

        data = {
            "total_cakes": total_cakes,
            "total_customers": total_customers,
            "total_orders": total_orders,
            "total_reviews": total_reviews,
            "order_status": {
                "pending": pending_orders,
                "confirmed": confirmed_orders,
                "preparing": preparing_orders,
                "delivered": delivered_orders,
                "cancelled": cancelled_orders
            }
        }

        return Response(
            data,
            status=status.HTTP_200_OK
        )
