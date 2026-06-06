from django.core.management.base import BaseCommand
from library.models import Author, Book, Borrowing, Reader
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Заповнює базу даних тестовими даними'

    def handle(self, *args, **kwargs):
        self.stdout.write('Видалення старих даних...')
        Borrowing.objects.all().delete()
        Book.objects.all().delete()
        Author.objects.all().delete()
        Reader.objects.filter(is_superuser=False).delete()

        self.stdout.write('Створення читачів...')
        readers = []
        for i in range(1, 6):
            reader = Reader.objects.create_user(
                username=f'reader{i}',
                password='password123',
                phone=f'+38050123456{i}'
            )
            readers.append(reader)

        self.stdout.write('Створення авторів...')
        authors = []
        for i in range(1, 6):
            author = Author.objects.create(
                name=f'Автор {i}',
                bio=f'Біографія відомого автора {i}.',
                birth_date=date(1970 + i, i, i * 2)
            )
            authors.append(author)

        self.stdout.write('Створення книг...')
        books = []
        for i in range(1, 11):
            book = Book.objects.create(
                title=f'Цікава книга {i}',
                author=authors[i % 5],
                description=f'Опис захоплюючої книги номер {i}.',
                isbn=f'123456789012{i % 10}',  # Рівно 13 символів
                published_date=date(2000 + i, 1, 15),
                pages=100 + (i * 20),
                available_copies=i % 3 + 1
            )
            books.append(book)

        self.stdout.write('Створення позик...')
        for i in range(5):
            Borrowing.objects.create(
                book=books[i],
                reader=readers[i],
                borrowed_date=date.today() - timedelta(days=10 - i),
                is_returned=(i % 2 == 0)
            )

        self.stdout.write(self.style.SUCCESS('Базу даних успішно заповнено!'))