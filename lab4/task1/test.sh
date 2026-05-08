#!/bin/bash

# Base URL for the Flask app
BASE_URL="http://127.0.0.1:5000"

echo "=== 1. Get all users (Initially) ==="
curl -X GET "$BASE_URL/users"
echo -e "\n\n"

echo "=== 2. Add a new user ==="
curl -s -X POST -H "Content-Type: application/json" -d '{"name": "John Doe", "email": "john@example.com"}' "$BASE_URL/users"
echo -e "\n\n"

echo "=== 3. Add another user ==="
curl -s -X POST -H "Content-Type: application/json" -d '{"name": "Jane Smith", "email": "jane@example.com"}' "$BASE_URL/users"
echo -e "\n\n"

echo "=== 4. Get all users (After insertions) ==="
curl -s -X GET "$BASE_URL/users"
echo -e "\n\n"

echo "=== 5. Get a specific user (ID: 1) ==="
curl -s -X GET "$BASE_URL/users/1"
echo -e "\n\n"

echo "=== 6. Update user (ID: 1) ==="
curl -s -X PUT -H "Content-Type: application/json" -d '{"name": "John Doe Updated", "email": "john.updated@example.com"}' "$BASE_URL/users/1"
echo -e "\n\n"

echo "=== 7. Delete user (ID: 2) ==="
curl -s -X DELETE "$BASE_URL/users/2"
echo -e "\n\n"

echo "=== 8. Get all users (After deletion) ==="
curl -s -X GET "$BASE_URL/users"
echo -e "\n"