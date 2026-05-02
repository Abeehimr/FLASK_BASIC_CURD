
class Book:
    def __init__(self,ID, title, author, year):
        self.ID = ID
        self.title = title
        self.author = author
        self.year = year

    def get_dict(self):
        return {
            'id': self.ID,
            'title': self.title,
            'author': self.author,
            'year': self.year
        }