class Book:
    total_books = 0
    
    def _init_(self, title, author, color="blue", pages=250):
        self._title = title
        self._author = author
        self._color = color
        self._pages = pages
        Book.total_books += 1
        self._id = Book.total_books
    
    def get_info(self):
        return f"'{self._title}' by {self._author} ({self._color}, {self._pages} pages)"
    
    def set_color(self, color):
        self._color = color
    
    def _str_(self):
        return self.get_info()
