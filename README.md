
# Flask REST API - User Management

## Project Description
This project is a simple REST API built using Python and Flask to manage user data.

## Technologies Used
- Python
- Flask
- Postman

## Features
- GET: Retrieve all users
- POST: Add a new user
- PUT: Update an existing user
- DELETE: Delete a user

## How to Run

1. Install Flask:
   `pip install flask`

2. Run the application:
   `python -m flask --app app run --debug`

3. Open in browser:
   `http://127.0.0.1:5000`

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /users | Get all users |
| POST | /users | Add a user |
| PUT | /users/ID | Update a user |
| DELETE | /users/ID | Delete a user |

## Note
User data is stored in an in-memory Python list. Data resets when the Flask server restarts.

## Author
Akshata Anil Patil
