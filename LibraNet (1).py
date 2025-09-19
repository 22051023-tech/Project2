from datetime import datetime
from typing import Dict, List, Type


# 🔹 Custom exception for handling errors
class LibraryException(Exception):
    pass


# 🔹 Base Class for all items
class LibraryItem:
    FINE_PER_DAY = 10  # Rs/day fine

    def __init__(self, item_id: int, title: str, author: str):
        self.item_id = item_id
        self.title = title
        self.author = author
        self.is_available = True
        self.borrow_date: datetime | None = None

    # ---- Common Operations ----
    def borrow_item(self, duration_str: str):
        if not self.is_available:
            raise LibraryException(f"Item already borrowed: {self.title}")
        try:
            days = int("".join(filter(str.isdigit, duration_str)))
            self.borrow_date = datetime.now()
            self.is_available = False
            print(f"{self.title} borrowed for {days} days.")
        except ValueError:
            raise LibraryException(f"Invalid duration format: {duration_str}")

    def return_item(self) -> int:
        if self.is_available:
            raise LibraryException(f"Item was not borrowed: {self.title}")

        self.is_available = True
        now = datetime.now()
        days_borrowed = (now - self.borrow_date).days if self.borrow_date else 0
        fine = days_borrowed * self.FINE_PER_DAY
        print(f"{self.title} returned. Fine: Rs {fine}")
        return fine

    def show_details(self):
        raise NotImplementedError("Subclass must implement show_details()")


# 🔹 Book
class Book(LibraryItem):
    def __init__(self, item_id: int, title: str, author: str, page_count: int):
        super().__init__(item_id, title, author)
        self.page_count = page_count

    def get_page_count(self) -> int:
        return self.page_count

    def show_details(self):
        print(f"📖 Book: {self.title} by {self.author}, Pages: {self.page_count}")


# 🔹 Playable Interface (via base class in Python)
class Playable:
    def play(self):
        raise NotImplementedError


# 🔹 Audiobook
class Audiobook(LibraryItem, Playable):
    def __init__(self, item_id: int, title: str, author: str, duration: float):
        super().__init__(item_id, title, author)
        self.duration = duration

    def play(self):
        print(f"▶️ Playing audiobook: {self.title} ({self.duration} hrs)")

    def show_details(self):
        print(f"🎧 Audiobook: {self.title} by {self.author}, Duration: {self.duration} hrs")


# 🔹 E-Magazine
class EMagazine(LibraryItem):
    def __init__(self, item_id: int, title: str, author: str, issue_number: str):
        super().__init__(item_id, title, author)
        self.issue_number = issue_number

    def archive_issue(self):
        print(f"📰 Archiving issue {self.issue_number} of {self.title}")

    def show_details(self):
        print(f"📰 E-Magazine: {self.title}, Issue: {self.issue_number}")


# 🔹 Library Manager
class Library:
    def __init__(self):
        self.items: Dict[int, LibraryItem] = {}

    def add_item(self, item: LibraryItem):
        self.items[item.item_id] = item

    def search_by_id(self, item_id: int) -> LibraryItem:
        if item_id not in self.items:
            raise LibraryException(f"Item not found with ID: {item_id}")
        return self.items[item_id]

    def search_by_type(self, item_type: Type[LibraryItem]) -> List[LibraryItem]:
        return [item for item in self.items.values() if isinstance(item, item_type)]


# 🔹 Demo
if __name__ == "__main__":
    try:
        library = Library()

        b1 = Book(101, "Python Basics", "Guido van Rossum", 350)
        a1 = Audiobook(102, "Fluent Python", "Luciano Ramalho", 12.5)
        m1 = EMagazine(103, "AI Today", "Editorial", "Sep-2025")

        library.add_item(b1)
        library.add_item(a1)
        library.add_item(m1)

        # Borrow & Return
        b1.borrow_item("7 days")
        b1.return_item()

        # Audiobook playback
        a1.play()

        # Archive issue
        m1.archive_issue()

        # Search by type
        books = library.search_by_type(Book)
        print(f"🔍 Found Books: {len(books)}")

    except LibraryException as e:
        print("Error:", e)
