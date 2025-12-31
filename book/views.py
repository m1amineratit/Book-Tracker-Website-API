from django.shortcuts import render
from rest_framework import generics
from .models import Book, UserBook
from .serializers import BookSerializer, UserBookSerializer, RegisterSerializer
from rest_framework.exceptions import NotFound
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly, AllowAny
from .permissions import IsOwner
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status
# Create your views here.

# auth views

class RegisterAPIView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({
                "detail" : "Successfully logged out"
            },
            status=status.HTTP_205_RESET_CONTENT
            )
        except Exception:
            return Response(
                {"error" : "Invalid or missing token"},
                status=status.HTTP_400_BAD_REQUEST
            )
    
# website views

class BooksAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all().order_by('-created_at')
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class SingleBookAPIView(generics.RetrieveAPIView):
    queryset = Book.objects.all().order_by('-created_at')
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwner]

class UserBookListAPIView(generics.ListCreateAPIView):
    serializer_class = UserBookSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserBook.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class SingleUserBookAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserBook.objects.all().order_by('-created_at')
    serializer_class = UserBookSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        return UserBook.objects.filter(user=self.request.user)
    def get_object(self):
        try:
            return UserBook.objects.get(
                pk=self.kwargs["pk"],
                user=self.request.user
                )
        except UserBook.DoesNotExist:
            raise NotFound(detail="Book not found")
