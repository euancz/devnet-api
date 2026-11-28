from flask import Flask, jsonify, request

libniryanenhanced = Flask(__name__)

books = {
    1: {"book_id": 1, "title": "Florante at Laura", "author": "Francisco Balagtas", "copies": 3, "available": 3},
    2: {"book_id": 2, "title": "The King in Yellow", "author": "Robert W. Chambers", "copies": 1, "available": 1},
    3: {"book_id": 3, "title": "House of Leaves", "author": "Mark Z. Danielewski", "copies": 2, "available": 2}
}

transactions = {}


# Endpoint 1: Get all books (CASSEY)
@libniryanenhanced.route("/api/books", methods=["GET"])
def get_books():

    if not books:
        return jsonify({
            "status": "error",
            "message": "No books found in the library catalog."
        }), 404

    return jsonify({
        "status": "success",
        "count": len(books),
        "data": list(books.values())
    }), 200


# Endpoint 2: Get a specific book (MOHAMMAD)
@libniryanenhanced.route("/api/books/<int:book_id>", methods=["GET"])
def get_book(book_id):

    book = books.get(book_id)

    if not book:
        return jsonify({
            "status": "error",
            "message": "Book not found."
        }), 404

    return jsonify({
        "status": "success",
        "data": book
    }), 200


# Endpoint 3: Add a book (MERCADO)
@libniryanenhanced.route("/api/books", methods=["POST"])
def add_book():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid JSON request."
        }), 400

    title = data.get("title")
    author = data.get("author")
    copies = data.get("copies")

    if not isinstance(title, str) or not title.strip():
        return jsonify({
            "status": "error",
            "message": "Invalid or missing title."
        }), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({
            "status": "error",
            "message": "Invalid or missing author."
        }), 400

    if type(copies) is not int or copies <= 0:
        return jsonify({
            "status": "error",
            "message": "Copies must be a positive integer."
        }), 400

    new_id = max(books.keys(), default=0) + 1

    new_book = {
        "book_id": new_id,
        "title": title.strip(),
        "author": author.strip(),
        "copies": copies,
        "available": copies
    }

    books[new_id] = new_book

    return jsonify({
        "status": "success",
        "message": "Book successfully added.",
        "data": new_book
    }), 201


# Endpoint 4: Borrow a book (QUIAMBAO)
@libniryanenhanced.route("/api/borrow", methods=["POST"])
def borrow_book():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid JSON request."
        }), 400

    student_id = data.get("student_id")
    book_id = data.get("book_id")

    if not student_id or type(book_id) is not int:
        return jsonify({
            "status": "error",
            "message": "Student ID and valid Book ID are required."
        }), 400

    book = books.get(book_id)

    if not book:
        return jsonify({
            "status": "error",
            "message": "Book not found."
        }), 404

    if book["available"] <= 0:
        return jsonify({
            "status": "error",
            "message": "No available copies of this book."
        }), 400

    transaction_id = max(transactions.keys(), default=0) + 1

    new_transaction = {
        "transaction_id": transaction_id,
        "student_id": student_id,
        "book_id": book_id,
        "status": "borrowed"
    }

    book["available"] -= 1
    transactions[transaction_id] = new_transaction

    return jsonify({
        "status": "success",
        "message": "Book successfully borrowed.",
        "data": new_transaction
    }), 201


# Endpoint 5: Return a book (SUBA)
@libniryanenhanced.route("/api/return/<int:transaction_id>", methods=["PUT"])
def return_book(transaction_id):

    transaction = transactions.get(transaction_id)

    if not transaction:
        return jsonify({
            "status": "error",
            "message": "Transaction not found."
        }), 404

    if transaction["status"] == "returned":
        return jsonify({
            "status": "error",
            "message": "Book already returned."
        }), 409

    book = books.get(transaction["book_id"])

    if not book:
        return jsonify({
            "status": "error",
            "message": "Book not found."
        }), 404

    book["available"] += 1
    transaction["status"] = "returned"

    return jsonify({
        "status": "success",
        "message": "Book successfully returned.",
        "data": transaction
    }), 200


if __name__ == "__main__":
    libniryanenhanced.run(host="127.0.0.1", port=5133, debug=True)