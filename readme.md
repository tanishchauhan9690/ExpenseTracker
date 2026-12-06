# Expense Tracker

## About

Expense Tracker is a web-based application developed using Python Flask and MySQL. It helps users manage their income and expenses and track their available balance.

## Features

- Add New Transactions
- View All Transactions
- Edit Existing Transactions
- Delete Transactions
- Calculate Total Income
- Calculate Total Expenses
- Automatically Calculate Available Balance
- Category-wise Transactions
- Mobile-Friendly Interface

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS

## Project Structure

```text
Expense Tracker/
│
├── app.py
├── db.py
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── edit.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open Project Folder

```bash
cd "Expense Tracker"
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows CMD:

```bash
venv\Scripts\activate
```

### 5. Install Requirements

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory:

```ini
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=expense_tracker
```

Replace the password with your own MySQL password.

### 7. Create MySQL Database

```sql
CREATE DATABASE expense_tracker;

USE expense_tracker;

CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    type ENUM('Income', 'Expense') NOT NULL,
    category VARCHAR(50) NOT NULL,
    date DATE NOT NULL
);
```

### 8. Run the Application

```bash
python app.py
```

Open in your browser:

```text
http://127.0.0.1:5000
```

## Security

- Database credentials are stored in `.env`.
- `.env` and virtual environment files are excluded using `.gitignore`.

## Author

TANISH