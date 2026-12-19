from django.core.management.base import BaseCommand
from django.utils import timezone
from books.models import Book

class Command(BaseCommand):
    help = "Insert Kalki's Ponniyin Selvan (Parts 1–5)"

    def handle(self, *args, **options):
        rows = [
            {
                "title": "Ponniyin Selvan – Part 1 (Pudhu Vellam)",
                "author": "Kalki Krishnamurthy",
                "description": "The epic begins: intrigue, travel and the Chola world.",
                "published_year": 1950,
                "cover_url": "covers/ps1.jpg",
                "pdf_url": "books/ps1.pdf",
            },
            {
                "title": "Ponniyin Selvan – Part 2 (Suzhal Kaatru)",
                "author": "Kalki Krishnamurthy",
                "description": "Plots thicken; alliances form and fracture.",
                "published_year": 1951,
                "cover_url": "covers/ps2.jpg",
                "pdf_url": "books/ps2.pdf",
            },
            {
                "title": "Ponniyin Selvan – Part 3 (Kottaip Pirivu)",
                "author": "Kalki Krishnamurthy",
                "description": "Turning points and revelations.",
                "published_year": 1952,
                "cover_url": "covers/ps3.jpg",
                "pdf_url": "books/ps3.pdf",
            },
            {
                "title": "Ponniyin Selvan – Part 4 (Mani Mekalai)",
                "author": "Kalki Krishnamurthy",
                "description": "The storm before the calm.",
                "published_year": 1953,
                "cover_url": "covers/ps4.jpg",
                "pdf_url": "books/ps4.pdf",
            },
            {
                "title": "Ponniyin Selvan – Part 5 (Thyaga Sigaram)",
                "author": "Kalki Krishnamurthy",
                "description": "A majestic finale to the saga.",
                "published_year": 1954,
                "cover_url": "covers/ps5.jpg",
                "pdf_url": "books/ps5.pdf",
            },
        ]

        created = 0
        for data in rows:
            obj, was_created = Book.objects.get_or_create(
                title=data["title"],
                author=data["author"],
                defaults={
                    "description": data["description"],
                    "published_year": data["published_year"],
                    "cover_url": data["cover_url"],
                    "pdf_url": data["pdf_url"],
                    "uploaded_at": timezone.now(),
                },
            )
            created += int(was_created)

        self.stdout.write(self.style.SUCCESS(f"✅ Seed complete. Inserted {created} book(s)."))
