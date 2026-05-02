# Flask SCD LAB

This repository contains basic Flask tasks for the SCD lab.

## Structure

- **task1/**: A simple Flask web application serving HTML templates (`home.html`, `about.html`, `skills.html`). 
- **task2/**: A RESTful API built with Flask for managing a collection of books (supports GET, POST, PUT, DELETE operations).
- **test.sh**: A bash script to test the `task2` REST API endpoints.

## Requirements

- Python 3
- [uv](https://github.com/astral-sh/uv) (for running the app)
- Flask

## Running the Applications

### Task 1 (Web UI)
```bash
uv run ./task1/app.py
```

### Task 2 (REST API)
```bash
uv run ./task2/app.py
```

## Testing

To run the API tests using the provided bash script (make sure Task 2 is running in another terminal):
```bash
./test.sh
```
