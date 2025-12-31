from rest_framework import serializers
from .models import Book, UserBook
from django.contrib.auth.models import User

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ('title', 'author', 'description', 'cover_image', 'genre', )

class UserBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserBook
        fields = ('user', 'book', 'status', 'review', )

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validate_data):
        user = User.objects.create_user(
            username=validate_data['username'],
            email=validate_data['email'],
            password=validate_data['password'],
        )
        return user