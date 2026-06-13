# kalsang
# SQLAlchemy Shop Database Assignment

## Overview

This project demonstrates how to use SQLAlchemy ORM with SQLite in Python. It includes database creation, table relationships, data insertion, queries, updates, and deletion operations.

## Technologies Used

* Python 3
* SQLAlchemy
* SQLite

## Database Tables

### User

* id (Primary Key)
* name
* email (Unique)

### Product

* id (Primary Key)
* name
* price

### Order

* id (Primary Key)
* user_id (Foreign Key)
* product_id (Foreign Key)
* quantity
* status (Boolean)

## Relationships

* One User can have many Orders.
* One Product can appear in many Orders.

## Features

* Create database tables
* Insert users, products, and orders
* Retrieve and display records
* Update product prices
* Delete users
* View unshipped orders
* Count total orders per user

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install SQLAlchemy
```

## Running the Project

Run the Python script:

```bash
python3 shop.py
```

## Project Structure

```text
.
├── shop.py
├── README.md
├── .gitignore
└── shop.db
## Author

kalsang
