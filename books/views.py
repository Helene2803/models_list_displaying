from django.shortcuts import render, get_object_or_404
from books.models import Book
from datetime import timedelta


def books_view(request, pub_date=None):
    template = 'books/books_list.html'
    context = {}
    if pub_date:
        get_object_or_404(Book, pub_date=pub_date)
        books = Book.objects.filter(pub_date=pub_date)
        pub_date = pub_date.date()

        # Все уникальные даты
        dates = Book.objects.values_list('pub_date', flat=True).distinct().order_by('pub_date')

        # Текущая дата
        current_date = pub_date

        # Предыдущая дата
        prev_date = None
        for date in dates:
            if date < current_date:
                prev_date = date
            else:
                break

        # Следующая дата
        next_date = None
        for date in reversed(dates):
            if date > current_date:
                next_date = date
            else:
                break
        context = {
            'books': books,
            'prev_date': prev_date,
            'next_date': next_date
        }
    else:
        books = Book.objects.all().order_by('-pub_date')
        context = {'books': books}
    return render(request, template, context)
