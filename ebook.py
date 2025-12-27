class Ebook:
    def __init__(self,title,author,pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        self.op = False 

    def open(self):
        self.op = True

    def close(self):
        self.op = False

    def next(self):
        if not self.op:
            print("The book is closed")
            return

        if self.current_page < self.pages:
            self.current_page += 1

    def prev(self):
        if not self.op:
            print("The book is closed")
            return

        if self.current_page > 1:
            self.current_page -= 1

    def status(self):
        if self.op:
            self.current_page = 1
            print('E-BOOK')
            print('------------')
            print(f'Title: {self.title}')
            print(f'Author: {self.author}')
            print(f'Pages: {self.pages}')
            print(f'Current page: {self.current_page}')
            print("Status:", "open" if self.op else "closed")
            print()

            




