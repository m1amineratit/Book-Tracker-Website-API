from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.BooksAPIView.as_view(), name='books'),
    path('book/<int:pk>/', views.SingleBookAPIView.as_view(), name='book_detail'),
    
    path('my-books/', views.UserBookListAPIView.as_view(), name='user-book-list'),
    path('my-books/<int:pk>/', views.SingleUserBookAPIView.as_view(), name='user-book-detail'),

    # auth urls
    path('auth/register/', views.RegisterAPIView.as_view(), name='register'),
    path('auth/logout/', views.LogoutAPIView.as_view(), name='logout')
]