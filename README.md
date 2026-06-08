# E-Commerce Backend API

A backend REST API built using **FastAPI**, **MySQL**, **SQLAlchemy**, and **JWT Authentication**.

This project was developed to practice real-world backend development concepts such as authentication, database management, API design, role-based access control, and CRUD operations.

---

## Project Overview

The application allows users to:

* Register and log in securely
* Browse products and categories
* Place orders
* Access features based on user roles (Admin / Customer)

The project follows REST API principles and uses JWT tokens for authentication.

---

## Features

### Authentication

* User Registration
* User Login
* JWT Token Authentication
* Password Hashing with Passlib & Bcrypt
* Protected Routes

### Product Management

* Create Product
* View Products
* Update Product
* Delete Product

### Category Management

* Create Category
* View Categories
* Update Category
* Delete Category

### Order Management

* Place Orders
* View Orders
* Admin Order Management
* Stock Quantity Update
* Total Price Calculation

### Database

* MySQL Integration
* SQLAlchemy ORM
* Table Relationships
* Foreign Keys

---

## Tech Stack

* Python
* FastAPI
* MySQL
* SQLAlchemy
* Pydantic
* JWT Authentication
* Passlib
* Uvicorn

---

## Project Structure

```text
ecommerce_project/
│
├── routers/
│   ├── auth.py
│   ├── product.py
│   ├── category.py
│   └── order.py
│
├── auth_handler.py
├── crud.py
├── database.py
├── dependencies.py
├── main.py
├── models.py
├── schemas.py
├── security.py
├── requirements.txt
└── README.md
```

---

## Database Tables

### Users

* id
* username
* email
* password (hashed)
* role

### Categories

* id
* name

### Products

* id
* name
* description
* price
* stock
* category_id

### Orders

* id
* user_id
* product_id
* quantity
* total_price

---

## API Endpoints

### Authentication

* POST /auth/register
* POST /auth/login

### Products

* GET /products
* GET /products/{id}
* POST /products
* PUT /products/{id}
* DELETE /products/{id}

### Categories

* GET /categories
* GET /categories/{id}
* POST /categories
* PUT /categories/{id}
* DELETE /categories/{id}

### Orders

* POST /orders
* GET /orders
* GET /orders/all

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd ecommerce_project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
uvicorn main:app --reload
```

---

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

## Key Concepts Demonstrated

* REST API Development
* CRUD Operations
* JWT Authentication
* Password Security
* Role-Based Access Control (RBAC)
* SQLAlchemy ORM
* Database Relationships
* Request Validation using Pydantic
* FastAPI Dependency Injection

---

## Future Improvements

* Shopping Cart
* Payment Gateway Integration
* Product Search
* Pagination
* Docker Support
* Unit Testing
* CI/CD Pipeline
* AWS Deployment

---

## Interview Discussion Points

This project helped me understand:

* How authentication works using JWT tokens
* How FastAPI handles request validation
* How SQLAlchemy interacts with a relational database
* How to design RESTful APIs
* How to implement role-based authorization
* How to structure a backend application for maintainability

---

## Author

**Sam**

Junior Python Backend Developer

**Skills:** Python, FastAPI, SQLAlchemy, MySQL, JWT Authentication
