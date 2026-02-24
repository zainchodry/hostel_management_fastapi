# Hostel Management System - FastAPI

A comprehensive RESTful API built with FastAPI for managing hostel operations, including student profiles, room allocations, payments, and complaint management.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Database Models](#database-models)
- [Authentication](#authentication)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **User Management**: Create and manage user accounts with role-based access
- **Student Profiles**: Maintain comprehensive student information
- **Hostel Management**: Manage multiple hostels and their details
- **Room Management**: Track rooms, capacity, and availability
- **Room Allocation**: Allocate students to rooms with conflict detection
- **Payment Management**: Process and track hostel fee payments
- **Complaint System**: Handle and track student complaints
- **Authentication**: Secure JWT-based authentication
- **Data Validation**: Pydantic-based request/response validation

## 🛠️ Tech Stack

- **Framework**: FastAPI 0.131.0
- **Database**: SQLAlchemy 2.0.46 (ORM)
- **Server**: Uvicorn 0.41.0
- **Authentication**: Python-Jose 3.5.0 with JWT
- **Password Hashing**: Passlib 1.7.4
- **Data Validation**: Pydantic 2.12.5
- **Environment Management**: Python-dotenv 1.2.1

## 📁 Project Structure

```
hostel_management_fastapi/
│
├── app/
│   ├── __init__.py
│   ├── config.py              # Configuration settings
│   ├── database.py            # Database connection & setup
│   ├── main.py                # FastAPI app initialization
│   │
│   ├── models/                # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py            # User model
│   │   ├── student_profile.py # Student profile model
│   │   ├── hostel.py          # Hostel model
│   │   ├── room.py            # Room model
│   │   ├── allocation.py      # Room allocation model
│   │   ├── payment.py         # Payment model
│   │   └── complaint.py       # Complaint model
│   │
│   ├── routes/                # API route handlers
│   │   ├── accounts.py        # User authentication & management
│   │   ├── hostels.py         # Hostel operations
│   │   ├── rooms.py           # Room operations
│   │   ├── allocations.py     # Room allocation operations
│   │   ├── payments.py        # Payment operations
│   │   └── complaints.py      # Complaint operations
│   │
│   ├── schemas/               # Pydantic request/response schemas
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── student_profile.py
│   │   ├── hostel.py
│   │   ├── room.py
│   │   ├── allocation.py
│   │   ├── payment.py
│   │   └── complaint.py
│   │
│   └── utils/                 # Utility functions
│       ├── dependencies.py    # Dependency injection
│       └── __init__.py
│
├── requirements.txt           # Project dependencies
└── README.md                  # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.8+
- pip or poetry
- SQLite/PostgreSQL (configured in config.py)

### Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd hostel_management_fastapi
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables** (if using .env file)
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## ⚙️ Configuration

The application configuration is managed in [app/config.py](app/config.py). Key settings include:

- **Database URL**: Configure your database connection
- **JWT Settings**: Secret key and expiration times
- **Security**: Password hashing algorithms
- **API Settings**: CORS, API title, and metadata

Example configuration variables:

```python
DATABASE_URL = "sqlite:///./hostel.db"
SECRET_KEY = "your-secret-key-here"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
```

## ▶️ Running the Application

### Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

The API will be available at `http://localhost:8000`

### Interactive Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 📡 API Endpoints

### Authentication (accounts.py)

- `POST /accounts/register` - Register a new user
- `POST /accounts/login` - User login
- `GET /accounts/me` - Get current user profile
- `PUT /accounts/me` - Update user profile

### Hostels (hostels.py)

- `GET /hostels` - List all hostels
- `POST /hostels` - Create a new hostel
- `GET /hostels/{hostel_id}` - Get hostel details
- `PUT /hostels/{hostel_id}` - Update hostel
- `DELETE /hostels/{hostel_id}` - Delete hostel

### Rooms (rooms.py)

- `GET /rooms` - List all rooms
- `POST /rooms` - Create a new room
- `GET /rooms/{room_id}` - Get room details
- `PUT /rooms/{room_id}` - Update room
- `DELETE /rooms/{room_id}` - Delete room

### Allocations (allocations.py)

- `GET /allocations` - List all allocations
- `POST /allocations` - Create allocation
- `GET /allocations/{allocation_id}` - Get allocation details
- `PUT /allocations/{allocation_id}` - Update allocation
- `DELETE /allocations/{allocation_id}` - Delete allocation

### Payments (payments.py)

- `GET /payments` - List all payments
- `POST /payments` - Record a payment
- `GET /payments/{payment_id}` - Get payment details
- `PUT /payments/{payment_id}` - Update payment
- `DELETE /payments/{payment_id}` - Delete payment

### Complaints (complaints.py)

- `GET /complaints` - List all complaints
- `POST /complaints` - File a complaint
- `GET /complaints/{complaint_id}` - Get complaint details
- `PUT /complaints/{complaint_id}` - Update complaint status
- `DELETE /complaints/{complaint_id}` - Delete complaint

## 🗄️ Database Models

### User

- User account management with authentication
- Email and password storage
- Role-based access control

### Student Profile

- Student information (name, enrollment number, etc.)
- Contact details
- Academic information

### Hostel

- Hostel details (name, location, capacity)
- Manager information
- Contact information

### Room

- Room details (room number, capacity, floor)
- Associated hostel
- Occupancy status

### Allocation

- Student to room assignment
- Allocation date and semester
- Status tracking

### Payment

- Fee payments and records
- Payment dates and amounts
- Payment status and methods

### Complaint

- Student complaints and issues
- Status tracking (pending, resolved, etc.)
- Complaint resolution history

## 🔐 Authentication

The system uses JWT (JSON Web Token) based authentication:

1. **Register**: Create a new user account
2. **Login**: Obtain JWT access token
3. **Access Protected Routes**: Include token in Authorization header:
   ```
   Authorization: Bearer <your-jwt-token>
   ```

Token expiration and refresh mechanisms are configured in [app/utils/dependencies.py](app/utils/dependencies.py).

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 coding standards
- Write docstrings for all functions and classes
- Add unit tests for new features
- Ensure all tests pass before submitting PR

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 📞 Support

For issues, questions, or suggestions, please open an issue on the repository.

## 🔄 Changelog

### Version 1.0.0

- Initial release
- Core hostel management features
- Authentication system
- Complaint and payment management
