from flask import Flask, render_template, jsonify, request
from schemas import Book
app = Flask(__name__)

books = {
    1: Book(1, "To Kill a Mockingbird", "Harper Lee", 1960),
    2: Book(2, "1984", "George Orwell", 1949),
    3: Book(3, "The Great Gatsby", "F. Scott Fitzgerald", 1925)
}

def get_new_book_id():
    if books:
        return max(books.keys()) + 1
    else:
        return 1

@app.route("/books", methods=["GET"])
def get_books():
    return jsonify([book.get_dict() for book in books.values()]), 200


@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = books.get(book_id, None)
    if book:
        return jsonify(book.get_dict()), 200
    else:
        return jsonify({"error": "Book not found"}), 404

@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()
    if not data or not all(k in data for k in ("title", "author", "year")):
        return jsonify({"error": "Invalid data"}), 400
    
    new_book = Book(
        ID=get_new_book_id(),
        title=data["title"],
        author=data["author"],
        year=data["year"]
    )
    books[new_book.ID] = new_book
    return jsonify(new_book.get_dict()), 201

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid data"}), 400
    
    book = books.get(book_id, None)
    if not book:
        return jsonify({"error": "Book not found"}), 404


    book.title = data.get("title", book.title)
    book.author = data.get("author", book.author)
    book.year = data.get("year", book.year)
    
    return jsonify(book.get_dict()), 200

@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    if book_id in books:
        del books[book_id]
        return jsonify({"message": "Book deleted"}), 200
    else:
        return jsonify({"error": "Book not found"}), 404
    
def main():
    app.run(debug=True)
    
if __name__ == "__main__":
    main()
