from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.serializers import RegisterSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsCustomer
# Create your views here.


class RegisterView(APIView):

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    'message': 'Registration successful'
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class CustomerLoginView(TokenObtainPairView):

    def post(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        if serializer.user.role != 'customer':
            raise AuthenticationFailed("Only customers can login")

        return Response(serializer.validated_data)


class ProtectedTestView(APIView):

    permission_classes = [IsAuthenticated, IsCustomer]

    def get(self, request):

        return Response({
            "message": "Welcome! You are authenticated.",
            "username": request.user.username,
            "role": request.user.role
        })