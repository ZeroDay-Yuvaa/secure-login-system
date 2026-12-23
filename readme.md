# Secure Login System

## Project Overview
A Python Flask-based secure login web application designed to protect user accounts through password hashing, input validation, and session management.

## Features
- User registration and login
- Bcrypt password hashing
- Input validation
- SQL injection protection using parameterized queries
- Session management
- Secure logout functionality
- CSRF protection using Flask-WTF
- Protected user dashboard

## Technologies Used
- Python
- Flask
- SQLite
- Flask-Bcrypt
- Flask-WTF
- HTML
- CSS

## Project Structure
```text
Secure-Login-System/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── templates/
├── static/
└── screenshots/
```

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set a secret key:

```bash
export SECRET_KEY="your-secret-key"
```

5. Initialize the database:

```bash
python3 database.py
```

6. Run the application:

```bash
python3 app.py
```

7. Open `http://127.0.0.1:5000`.

## Security Testing
- Password hashing verification
- SQL injection protection testing
- CSRF protection testing
- Unauthorized dashboard access testing
- Session and logout testing

## Disclaimer
This project is developed for educational purposes and local security testing.
