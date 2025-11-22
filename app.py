from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory storage (simulating a database for simplicity)
# In a real project, you would connect this to MySQL or MongoDB.
books = [
    {"id": 1, "title": "The Alchemist", "author": "Paulo Coelho"},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin"}
]

@app.route('/')
def home():
    return "<h1>Welcome to the  Book Tracking System!</h1><p>Version 1.0 - Deployed via Jenkins</p>"

# 1. GET - List all books
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# 2. POST - Add a new book
@app.route('/books', methods=['POST'])
def add_book():
    new_book = request.get_json()
    # Simple ID generation
    new_book['id'] = len(books) + 1
    books.append(new_book)
    return jsonify(new_book), 201

if __name__ == '__main__':
    # Host='0.0.0.0' is crucial for Docker to expose the server
    app.run(host='0.0.0.0', port=5000)