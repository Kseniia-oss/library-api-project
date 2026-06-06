from django.contrib import admin
from .models import Reader, Author, Book, Borrowing

@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone', 'registration_date')

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_date', 'book_count')
    search_fields = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'available_copies')
    list_filter = ('author', 'available_copies')
    search_fields = ('title', 'isbn')

@admin.register(Borrowing)
class BorrowingAdmin(admin.ModelAdmin):
    list_display = ('book', 'reader', 'borrowed_date', 'is_returned')
    list_filter = ('is_returned', 'borrowed_date')
    search_fields = ('book__title', 'reader__username')