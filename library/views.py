from rest_framework import generics, permissions
from .models import Author, Book, Borrowing
from .serializers import AuthorSerializer, BookSerializer, BorrowingSerializer
from .permissions import IsAdminOrReadOnly, IsBorrowerOrAdmin
from drf_spectacular.utils import extend_schema

@extend_schema(tags=['Authors'])
class AuthorListCreateAPIView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAdminOrReadOnly]

@extend_schema(tags=['Authors'])
class AuthorDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    lookup_url_kwarg = 'author_id'
    permission_classes = [IsAdminOrReadOnly]

@extend_schema(tags=['Books'])
class BookListCreateAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAdminOrReadOnly]

@extend_schema(tags=['Books'])
class BookDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAdminOrReadOnly]

@extend_schema(tags=['Borrowings'])
class BorrowingListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = BorrowingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Borrowing.objects.all()
        return Borrowing.objects.filter(reader=self.request.user)

    def perform_create(self, serializer):
        serializer.save(reader=self.request.user)

@extend_schema(tags=['Borrowings'])
class BorrowingDetailAPIView(generics.RetrieveUpdateAPIView):
    queryset = Borrowing.objects.all()
    serializer_class = BorrowingSerializer
    permission_classes = [permissions.IsAuthenticated, IsBorrowerOrAdmin]

@extend_schema(summary="Отримати список доступних книг", description="Повертає список книг, які є в наявності (кількість копій > 0)", tags=['Books'])
class AvailableBookListAPIView(generics.ListAPIView):
    serializer_class = BookSerializer
    queryset = Book.objects.filter(available_copies__gt=0)