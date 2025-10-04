# Django Expense Tracking API

A RESTful API for tracking personal expenses built with Django and Django REST Framework.

## 📋 Features

- **User Management**: Simple user model with username and email (no authentication)
- **Expense CRUD Operations**: Create, read, update, and delete expenses
- **Category Organization**: Categorize expenses as Food, Travel, or Utilities
- **Date Range Filtering**: Retrieve expenses within a specific date range
- **Monthly Category Summary**: Get expense totals per category for any month
- **Positive Amount Validation**: Ensures all expenses have positive amounts

## 🛠️ Technology Stack

- **Django 4.2+**: Core web framework
- **Django REST Framework 3.14+**: RESTful API framework
- **SQLite**: Database (default Django database)
- **Python 3.8+**: Programming language

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher installed
- pip (Python package manager)
- Virtual environment (recommended)

### Installation Steps

1. **Clone or navigate to the project directory**

   ```bash
   cd Test_Task-Pageloot
   ```

2. **Create and activate virtual environment**

   **Windows (PowerShell):**

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations** (already done, but for reference)

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for admin access)

   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the API**
   - API Base URL: `http://127.0.0.1:8000/api/`
   - Admin Interface: `http://127.0.0.1:8000/admin/`
   - DRF Browsable API: Available for all endpoints

## 📚 API Documentation

### Base URL

```
http://127.0.0.1:8000/api/
```

---

## 👤 User Endpoints

### 1. List All Users

- **Endpoint**: `GET /api/users/`
- **Description**: Retrieve a list of all users
- **Response**: `200 OK`

**Example Response:**

```json
[
  {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  }
]
```

### 2. Create User

- **Endpoint**: `POST /api/users/`
- **Description**: Create a new user
- **Request Body**:
  ```json
  {
    "username": "john_doe",
    "email": "john@example.com"
  }
  ```
- **Response**: `201 Created`

### 3. Retrieve User

- **Endpoint**: `GET /api/users/{id}/`
- **Description**: Get details of a specific user
- **Response**: `200 OK`

### 4. Update User

- **Endpoint**: `PUT /api/users/{id}/`
- **Description**: Update user information
- **Request Body**:
  ```json
  {
    "username": "john_updated",
    "email": "john_new@example.com"
  }
  ```
- **Response**: `200 OK`

### 5. Delete User

- **Endpoint**: `DELETE /api/users/{id}/`
- **Description**: Delete a user (cascade deletes their expenses)
- **Response**: `204 No Content`

---

## 💰 Expense Endpoints

### 1. List All Expenses

- **Endpoint**: `GET /api/expenses/`
- **Description**: Retrieve a list of all expenses
- **Response**: `200 OK`

**Example Response:**

```json
[
  {
    "id": 1,
    "user": 1,
    "user_details": {
      "id": 1,
      "username": "john_doe",
      "email": "john@example.com"
    },
    "title": "Grocery Shopping",
    "amount": "150.50",
    "date": "2024-10-01",
    "category": "Food"
  }
]
```

### 2. Create Expense

- **Endpoint**: `POST /api/expenses/`
- **Description**: Create a new expense
- **Request Body**:
  ```json
  {
    "user": 1,
    "title": "Grocery Shopping",
    "amount": "150.50",
    "date": "2024-10-01",
    "category": "Food"
  }
  ```
- **Validation Rules**:
  - `amount` must be positive (> 0)
  - `category` must be one of: "Food", "Travel", "Utilities"
  - `date` format: YYYY-MM-DD
- **Response**: `201 Created`

**Error Example (Negative Amount):**

```json
{
  "amount": ["Amount must be positive (greater than 0)."]
}
```

### 3. Retrieve Expense

- **Endpoint**: `GET /api/expenses/{id}/`
- **Description**: Get details of a specific expense
- **Response**: `200 OK`

### 4. Update Expense

- **Endpoint**: `PUT /api/expenses/{id}/` or `PATCH /api/expenses/{id}/`
- **Description**: Update expense information
- **Request Body** (full update with PUT):
  ```json
  {
    "user": 1,
    "title": "Updated Grocery Shopping",
    "amount": "175.00",
    "date": "2024-10-01",
    "category": "Food"
  }
  ```
- **Response**: `200 OK`

### 5. Delete Expense

- **Endpoint**: `DELETE /api/expenses/{id}/`
- **Description**: Delete an expense
- **Response**: `204 No Content`

---

## 📊 Custom Endpoints

### 1. List Expenses by Date Range

- **Endpoint**: `GET /api/expenses/by-date-range/`
- **Description**: Filter expenses for a specific user within a date range
- **Query Parameters**:
  - `user_id` (required): User ID
  - `start_date` (required): Start date (YYYY-MM-DD)
  - `end_date` (required): End date (YYYY-MM-DD)

**Example Request:**

```
GET /api/expenses/by-date-range/?user_id=1&start_date=2024-01-01&end_date=2024-12-31
```

**Example Response:**

```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  },
  "date_range": {
    "start": "2024-01-01",
    "end": "2024-12-31"
  },
  "count": 25,
  "expenses": [
    {
      "id": 1,
      "user": 1,
      "user_details": {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com"
      },
      "title": "Grocery Shopping",
      "amount": "150.50",
      "date": "2024-10-01",
      "category": "Food"
    }
  ]
}
```

### 2. Category Summary (Monthly)

- **Endpoint**: `GET /api/expenses/category-summary/`
- **Description**: Calculate total expenses per category for a given month
- **Query Parameters**:
  - `user_id` (required): User ID
  - `year` (required): Year (e.g., 2024)
  - `month` (required): Month (1-12)

**Example Request:**

```
GET /api/expenses/category-summary/?user_id=1&year=2024&month=10
```

**Example Response:**

```json
{
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  },
  "period": {
    "year": 2024,
    "month": 10
  },
  "summary": {
    "Food": 450.75,
    "Travel": 1200.0,
    "Utilities": 235.5
  },
  "total": 1886.25,
  "expense_count": 12
}
```

---

## 🧪 Testing the API

### Using cURL

**Create a User:**

```bash
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "email": "john@example.com"}'
```

**Create an Expense:**

```bash
curl -X POST http://127.0.0.1:8000/api/expenses/ \
  -H "Content-Type: application/json" \
  -d '{
    "user": 1,
    "title": "Grocery Shopping",
    "amount": "150.50",
    "date": "2024-10-01",
    "category": "Food"
  }'
```

**Get Date Range:**

```bash
curl "http://127.0.0.1:8000/api/expenses/by-date-range/?user_id=1&start_date=2024-01-01&end_date=2024-12-31"
```

**Get Category Summary:**

```bash
curl "http://127.0.0.1:8000/api/expenses/category-summary/?user_id=1&year=2024&month=10"
```

### Using Django REST Framework Browsable API

1. Start the server: `python manage.py runserver`
2. Open browser and navigate to: `http://127.0.0.1:8000/api/`
3. Use the web interface to interact with all endpoints
4. Forms are automatically generated for POST/PUT requests

### Using Postman

1. Import the base URL: `http://127.0.0.1:8000/api/`
2. Create requests for each endpoint
3. Set `Content-Type: application/json` for POST/PUT requests
4. Add request bodies as raw JSON

---

## 📁 Project Structure

```
Test_Task-Pageloot/
├── expense_tracker/          # Django project settings
│   ├── __init__.py
│   ├── settings.py          # Project configuration
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
├── expenses/                 # Main application
│   ├── migrations/          # Database migrations
│   ├── __init__.py
│   ├── admin.py             # Admin interface configuration
│   ├── apps.py
│   ├── models.py            # User and Expense models
│   ├── serializers.py       # DRF serializers with validation
│   ├── views.py             # API ViewSets and endpoints
│   ├── urls.py              # App URL routing
│   └── tests.py
├── memory-bank/             # Project documentation
├── venv/                    # Virtual environment
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
├── db.sqlite3              # SQLite database
└── README.md               # This file
```

---

## ✅ Validation Rules

### Expense Validation

1. **Amount**: Must be a positive number (> 0)

   - ❌ Invalid: `0`, `-50.00`
   - ✅ Valid: `0.01`, `150.50`, `1000.00`

2. **Category**: Must be one of the predefined choices

   - ✅ Valid: `"Food"`, `"Travel"`, `"Utilities"`
   - ❌ Invalid: `"Entertainment"`, `"food"` (case-sensitive)

3. **Date**: Must be in YYYY-MM-DD format
   - ✅ Valid: `"2024-10-01"`
   - ❌ Invalid: `"10/01/2024"`, `"2024-10-1"`

### User Validation

1. **Username**: Must be unique
2. **Email**: Must be unique and valid email format

---

## 🎯 Key Features Explained

### 1. Cascade Delete

When a user is deleted, all their associated expenses are automatically deleted.

### 2. Query Optimization

The API uses `select_related()` to optimize database queries and reduce the number of queries when fetching expenses with user details.

### 3. Comprehensive Error Messages

All validation errors return clear, descriptive messages:

```json
{
  "amount": ["Amount must be positive (greater than 0)."],
  "category": ["Category must be one of: Food, Travel, Utilities"]
}
```

### 4. Flexible Date Filtering

The date range endpoint accepts any valid date range and returns filtered results with metadata.

---

## 🔧 Development Notes

### Database

- Using SQLite (default Django database)
- Database file: `db.sqlite3`
- For production, consider PostgreSQL or MySQL

### Admin Interface

- Access: `http://127.0.0.1:8000/admin/`
- Create superuser: `python manage.py createsuperuser`
- Provides easy data management during development

### API Response Format

All responses are in JSON format with appropriate HTTP status codes:

- `200 OK`: Successful GET/PUT/PATCH
- `201 Created`: Successful POST
- `204 No Content`: Successful DELETE
- `400 Bad Request`: Validation errors
- `404 Not Found`: Resource doesn't exist

---

## 📝 Example Workflow

1. **Create a User**

   ```
   POST /api/users/
   {"username": "alice", "email": "alice@example.com"}
   ```

2. **Create Expenses**

   ```
   POST /api/expenses/
   {"user": 1, "title": "Lunch", "amount": "25.50", "date": "2024-10-01", "category": "Food"}

   POST /api/expenses/
   {"user": 1, "title": "Flight Ticket", "amount": "450.00", "date": "2024-10-15", "category": "Travel"}
   ```

3. **Get All Expenses**

   ```
   GET /api/expenses/
   ```

4. **Filter by Date Range**

   ```
   GET /api/expenses/by-date-range/?user_id=1&start_date=2024-10-01&end_date=2024-10-31
   ```

5. **Get Monthly Summary**
   ```
   GET /api/expenses/category-summary/?user_id=1&year=2024&month=10
   ```

---

## 🐛 Troubleshooting

### Issue: "No module named django"

**Solution**: Activate virtual environment

```bash
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate      # macOS/Linux
```

### Issue: "Table doesn't exist"

**Solution**: Run migrations

```bash
python manage.py migrate
```

### Issue: "Port already in use"

**Solution**: Use a different port

```bash
python manage.py runserver 8080
```

---

## 📄 License

This project is for demonstration purposes (Pageloot test task).

## 👤 Author

Developed as a test task for Pageloot.

---

## 🎉 Summary

This Django REST API provides a complete expense tracking system with:

- ✅ Full CRUD operations for Users and Expenses
- ✅ Date range filtering
- ✅ Monthly category summaries
- ✅ Comprehensive validation
- ✅ Clean, RESTful API design
- ✅ Well-documented endpoints

For questions or issues, refer to Django and Django REST Framework documentation.
