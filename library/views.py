from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Author, Book, Borrowing
from .serializers import AuthorSerializer, BookSerializer, BookDetailSerializer, BorrowingSerializer

# Допоміжна функція для форматування відповіді
def custom_response(queryset, serializer_class, many=True):
    serializer = serializer_class(queryset, many=many)
    if many:
        return Response({
            "count": queryset.count() if hasattr(queryset, 'count') else len(queryset),
            "data": serializer.data
        })
    return Response(serializer.data)

@api_view(['GET'])
def author_list(request):
    authors = Author.objects.all()
    return custom_response(authors, AuthorSerializer)

@api_view(['GET'])
def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    return custom_response(author, AuthorSerializer, many=False)

@api_view(['GET'])
def book_list(request):
    books = Book.objects.all()
    return custom_response(books, BookSerializer)

@api_view(['GET'])
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    # Використовуємо детальний серіалізатор (з бонусу)
    return custom_response(book, BookDetailSerializer, many=False)

@api_view(['GET'])
def borrowing_list(request):
    borrowings = Borrowing.objects.all()
    return custom_response(borrowings, BorrowingSerializer)

@api_view(['GET'])
def available_books(request):
    books = Book.objects.filter(available_copies__gt=0)
    return custom_response(books, BookSerializer)