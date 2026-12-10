# Day 22 - Python Magic Methods


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f'"{self.title}" by {self.author}'

    def __len__(self):
        return self.pages

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return (
            self.title == other.title
            and self.author == other.author
            and self.pages == other.pages
        )


book1 = Book("Atomic Habits", "James Clear", 320)
book2 = Book("Atomic Habits", "James Clear", 320)

print(book1)
print("Pages:", len(book1))
print("Books are equal:", book1 == book2)
