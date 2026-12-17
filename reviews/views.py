from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from orders.models import Order
from reviews.models import Review
from reviews.serializers import ReviewSerializer

# Create your views here.
# Add Review API
class AddReviewView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        order_id = request.data.get('order')

        order = Order.objects.filter(
            id=order_id,
            customer=request.user
        ).first()

        if order is None:
            return Response(
                {"message": "Order not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        if order.status != 'delivered':
            return Response(
                {"message": "You can review only delivered orders."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if Review.objects.filter(order=order).exists():
            return Response(
                {"message": "Review already submitted for this order."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = ReviewSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(order=order)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

# View All Reviews API
class ViewAllReviewsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        reviews = Review.objects.all().order_by('created_at')

        serializer = ReviewSerializer(reviews, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

#My Reviews API
class MyReviewsView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        reviews = Review.objects.filter(
            order__customer=request.user
        ).order_by('-created_at')

        serializer = ReviewSerializer(reviews, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        ) 

# Delete Review API
class DeleteReviewView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        review = Review.objects.filter(
            id=pk,
            order__customer=request.user
        ).first()

        if review is None:
            return Response(
                {"message": "Review not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        review.delete()

        return Response(
            {"message": "Review deleted successfully."},
            status=status.HTTP_200_OK
        )
    