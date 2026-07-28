# IT Asset Management System

## 📖 Overview

This project was developed during my software engineering internship at **Sonelgaz Relizane** .

The existing IT equipment management system presented several challenges, including complex data entry processes, the lack of user authentication and role-based authorization, limited repair tracking, and an unintuitive interface that often led to user errors and reduced operational efficiency.

To address these challenges, a web-based IT asset management system was developed with the following improvements:

- **Modern user interface** featuring intuitive navigation and simplified data entry forms.
- **Secure authentication** with role-based access control for administrators and employees.
- **Streamlined data entry** through dropdown menus and pre-defined options to reduce errors.
- **Comprehensive repair tracking** with equipment maintenance history and lifecycle monitoring.
- **Flexible management** allowing administrators to easily add new equipment types, brands, models, departments, and services.

The application centralizes IT asset management, streamlines daily operations, and improves usability, security, and equipment traceability while preserving the organization's existing workflow.

> **Note:** The data included in this repository is fictional and provided solely for demonstration purposes. No real organizational or personal data from Sonelgaz is included.

## ✨ Features

- **Equipment Management:** Register, update, and monitor IT assets such as computers, printers, scanners, and other devices.
- **Equipment Assignment:** Assign equipment to employees and maintain assignment history.
- **Repair Tracking:** Record maintenance operations and equipment repair history.
- **Status Management:** Track equipment lifecycle (In Use, In Repair, In Stock, To Replace, etc.).
- **User & Organization Management:** Manage employees, departments, and organizational structure.
- **Report Generation:** Generate equipment assignment reports (décharges).
- **Filtering & Search:** Search equipment using multiple criteria including type, brand, status, and department.
- **Data Export:** Export inventory data to PDF, CSV, and Excel.
- **Role-Based Access Control:** Separate administrator and employee permissions.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- MySQL
- pip

### Installation

```bash
git clone https://github.com/Meriem-ht/it-asset-management-system
cd parc
```

Create a virtual environment:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the database in a `.env` file:

```env
DB_NAME=
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_PORT=3306
```

Run the migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

(Optional) Populate the database with demonstration data:

```bash
python manage.py load_demo_data
```

Run the development server:

```bash
python manage.py runserver
```

## � Docker Setup

Alternatively, you can run the application using Docker and Docker Compose:

### Prerequisites

- Docker
- Docker Compose

### Quick Start

```bash
# Clone the repository
git clone https://github.com/Meriem-ht/it-asset-management-system
cd parc

# Build and start the containers
docker compose up --build

# In another terminal, run migrations
docker compose exec web python manage.py migrate

# Create an administrator account
docker compose exec web python manage.py createsuperuser

# (Optional) Load demonstration data
docker compose exec web python manage.py load_demo_data
```

The application will be available at `http://localhost:8000`


## �👥 User Roles

### Administrator

- Manage users and organizational structure.
- Configure equipment types, brands, and models.
- Manage the complete IT inventory.

### Employee

- Register and assign equipment.
- Update equipment status and repair history.
- Search equipment records.
- Generate assignment reports.

## 📂 Project Structure

```text
parc/
├── main/          # Django application
├── parc/          # Project configuration
├── static/
├── manage.py
└── requirements_temp.txt
```


## 👤 Author

Developed by **Meriem Hathat** during a software engineering internship at **Sonelgaz Relizane** (**August 2023 – September 2023**).
