class Book:
    def __init__(self, title, genre, author):
        self.title = title
        self.genre = genre
        self.author = author

    def __str__(self):
         return f"{self.title} by {self.author} under the genre of {self.genre}"


book1 = Book(title = "The Hobbit", genre = "Fantasy", author = "Tolkien")
book2 = Book(title= "Dune", genre = "Sci-Fi", author = "Herbert")

print(book1)
print(book2)