from django.test import TestCase
from django.urls import reverse

from .models import Book

class BookTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.book = Book.objects.create(
            title ="A goog title",
            subtitle = "An excelent Subtitle",
            author = "Milton Kapa",
            isbn="1234567890123",
        )

    def test_book_content(self):
        self.assertEqual(self.book.title, "A goog title")
        self.assertEqual(self.book.subtitle, "An excelent Subtitle")
        self.assertEqual(self.book.author, "Milton Kapa")
        self.assertEqual(self.book.isbn, "1234567890123")

    def test_book_listview(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "excelent Subtitle")
        self.assertTemplateUsed(response, "books/book_list.html")
