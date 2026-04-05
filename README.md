# Smart Finance Tracker API

A comprehensive REST API for managing personal financial records with analytics capabilities. Built with FastAPI and SQLAlchemy, featuring a clean layered architecture.

## 🚀 Features

- **User Management**: Create, read, update, and delete user accounts
- **Category Management**: Organize expenses and income into categories
- **Record Tracking**: Log financial transactions with detailed information
- **Advanced Filtering**: Filter records by type, category, user, and date
- **Financial Analytics**: Get summaries, category-wise breakdowns, and monthly reports
- **Data Validation**: Robust input validation using Pydantic
- **Database Integration**: MySQL support with SQLAlchemy ORM
- **Auto-generated Documentation**: Interactive API docs with Swagger UI

## 🛠 Tech Stack

- **Backend Framework**: FastAPI
- **Database**: MySQL (TiDB Cloud compatible)
- **ORM**: SQLAlchemy 2.0
- **Data Validation**: Pydantic v2
- **ASGI Server**: Uvicorn
- **Python Version**: 3.13+
- **Architecture**: Layered (Controllers → Services → Repositories → Models)

## 📁 Project Structure

```
financial-tracker/
├── app/
│   ├── config/
│   │   ├── database.py          # Database configuration
│   │   └── config.py            # App configuration
│   ├── controllers/
│   │   ├── user_controller.py      # User endpoints
│   │   ├── category_controller.py  # Category endpoints
│   │   ├── record_controller.py    # Record endpoints
│   │   └── analytics_controller.py # Analytics endpoints
│   ├── models/
│   │   ├── schemas.py          # Pydantic models
│   │   ├── user.py             # User ORM model
│   │   ├── category.py         # Category ORM model
│   │   └── records.py          # Record ORM model
│   ├── repositories/
│   │   ├── user_repository.py      # User data access
│   │   ├── category_repository.py  # Category data access
│   │   └── record_repository.py    # Record data access
│   ├── services/
│   │   ├── user_service.py         # User business logic
│   │   ├── category_service.py     # Category business logic
│   │   ├── record_service.py       # Record business logic
│   │   └── analytics_service.py    # Analytics business logic
│   ├── database.py             # Database alias
│   ├── main.py                 # FastAPI app entry point
│   └── __init__.py
├── myenv/                      # Virtual environment
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── test_api.py                 # API testing script
└── README.md                   # This file
```

## 🔧 Installation

### Prerequisites

- Python 3.13 or higher
- MySQL database (local or cloud)
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd financial-tracker
   ```

2. **Create virtual environment**
   ```bash
   python -m venv myenv
   myenv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure database**
   - Update `app/config/database.py` with your MySQL connection details
   - Or set environment variables in `.env` file

5. **Run database migrations**
   ```bash
   # Tables are created automatically when the app starts
   ```

## 🚀 Running the Application

### Development Mode

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API Base URL**: http://127.0.0.1:8000
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc
- **Health Check**: http://127.0.0.1:8000/health

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```




### Response Format

All responses follow this structure:
```json
{
  "data": "...",
  "message": "Success",
  "status_code": 200
}
```

Error responses:
```json
{
  "detail": "Error message",
  "status_code": 400
}
```

## 🔗 API Endpoints

### User Management

#### Create User
```http
POST /users/
Content-Type: application/json

{
  "name": "John Doe",
  "role": "admin"
}
```

#### Get All Users
```http
GET /users/
```

#### Get User by ID
```http
GET /users/{user_id}
```

#### Update User
```http
PUT /users/{user_id}
Content-Type: application/json

{
  "name": "Jane Doe",
  "role": "viewer"
}
```

#### Delete User
```http
DELETE /users/{user_id}
```

### Category Management

#### Create Category
```http
POST /categories/
Content-Type: application/json

{
  "name": "Groceries"
}
```

#### Get All Categories
```http
GET /categories/
```

#### Get Category by ID
```http
GET /categories/{category_id}
```

#### Update Category
```http
PUT /categories/{category_id}
Content-Type: application/json

{
  "name": "Food & Groceries"
}
```

#### Delete Category
```http
DELETE /categories/{category_id}
```

### Record Management

#### Create Record
```http
POST /records/
Content-Type: application/json

{
  "user_id": 1,
  "category_id": 1,
  "amount": 50.00,
  "type": "expense",
  "date": "2026-04-05",
  "notes": "Weekly groceries"
}
```

#### Get All Records
```http
GET /records/
```

#### Get Records with Filters
```http
GET /records/?type=expense&category_id=1&user_id=1
```

#### Get Record by ID
```http
GET /records/{record_id}
```

#### Update Record
```http
PUT /records/{record_id}
Content-Type: application/json

{
  "amount": 75.50,
  "type": "expense",
  "date": "2026-04-05"
}
```

#### Delete Record
```http
DELETE /records/{record_id}
```

### Analytics & Summaries

#### Get Overall Summary
```http
GET /summary/
```

Response:
```json
{
  "total_income": 5000.00,
  "total_expense": 3200.00,
  "balance": 1800.00
}
```

#### Get Category-wise Summary
```http
GET /summary/category
```

Response:
```json
{
  "Groceries": 800.00,
  "Transportation": 400.00,
  "Entertainment": 200.00
}
```

#### Get Monthly Summary
```http
GET /summary/monthly
```

Response:
```json
[
  {
    "month": "2026-04",
    "income": 5000.00,
    "expense": 3200.00,
    "balance": 1800.00
  }
]
```

## 🧪 Testing

### Using the Test Script

Run the included test script:
```bash
python test_api.py
```

### Manual Testing with cURL

Example test commands are provided in the API endpoints section above.

### Using Swagger UI

Visit `http://127.0.0.1:8000/docs` for interactive API testing.

## 🔒 Security Considerations

- **Input Validation**: All inputs are validated using Pydantic models
- **SQL Injection Protection**: SQLAlchemy parameterized queries
- **Error Handling**: Sensitive information not exposed in error messages
- **CORS**: Configure CORS settings for production deployment

## 🗄 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    role ENUM('admin', 'analyst', 'viewer') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Categories Table
```sql
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Records Table
```sql
CREATE TABLE records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    type ENUM('income', 'expense') NOT NULL,
    date DATE NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);
```

## 🚀 Deployment

### Docker Deployment

Create a `Dockerfile`:
```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t finance-tracker .
docker run -p 8000:8000 finance-tracker
```

### Cloud Deployment

The API can be deployed to:
- **Heroku**: Using the `uvicorn` command
- **AWS**: Using Elastic Beanstalk or ECS
- **Google Cloud**: Using Cloud Run
- **Azure**: Using App Service

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Write comprehensive docstrings
- Add unit tests for new features
- Update documentation for API changes
- Ensure all tests pass before submitting PR

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check the documentation at `/docs`
- Review the API logs for error details

## 🔄 Version History

- **v1.0.0** (2026-04-05)
  - Initial release
  - Basic CRUD operations for users, categories, records
  - Analytics and summary endpoints
  - MySQL database integration
  - Comprehensive error handling

---

**Built with ❤️ using FastAPI and SQLAlchemy**