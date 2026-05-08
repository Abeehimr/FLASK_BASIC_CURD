#! /usr/bin/bash

API_URL="http://127.0.1:5000/books"

# Test GET /books
echo "Testing GET /books"
curl -s $API_URL | jq
echo ""


# Test GET /books/1
echo "Testing GET /books/1"
curl -s "$API_URL/1" | jq
echo ""

# test GET /books/999 (non-existent book)
echo "Testing GET /books/999 (non-existent book)"
curl -s "$API_URL/999" | jq
echo ""

# Test POST /books
echo "Testing POST /books"
new_book='{"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960}'
curl -s -X POST -H "Content-Type: application/json" -d "$new_book" $API_URL | jq
echo ""

# Test GET /books again to see the new book
echo "Testing GET /books after adding a new book"
curl -s $API_URL | jq
echo ""

# Test POST /books with invalid data
echo "Testing POST /books with invalid data"
invalid_book='{"title": "Invalid Book"}'
curl -s -X POST -H "Content-Type: application/json" -d "$invalid_book" $API_URL | jq
echo ""


# test PUT /books/1
echo "Testing PUT /books/1"
updated_book='{"title": "The Great Gatsby (Updated)", "author": "F. Scott Fitzgerald"}'
curl -s -X PUT -H "Content-Type: application/json" -d "$updated_book" "$API_URL/1" | jq
echo ""

# test GET /books/1 to see the updated book
echo "Testing GET /books/1 after update"
curl -s "$API_URL/1" | jq
echo ""

# test DELETE /books/1
echo "Testing DELETE /books/1"
curl -s -X DELETE "$API_URL/1" | jq
echo ""

# test DELETE /books/1 to see if the book is deleted
echo "Testing DELETE /books/1 after deletion"
curl -s -X DELETE "$API_URL/1" | jq
echo ""


