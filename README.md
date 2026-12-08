
# HIMS — Hardware Inventory Management System

![Version](https://img.shields.io/badge/Version-2.0-teal)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![Django](https://img.shields.io/badge/Django-6.0-green)
![Database](https://img.shields.io/badge/Database-SQLite-blue)
![Status](https://img.shields.io/badge/Status-Academic_Project-orange)

## Overview

Hardware Inventory Management System (HIMS) is a
web-based application designed to simplify inventory
management, billing and financial analysis for hardware
stores.

The system provides a centralized platform for managing
products, monitoring stock levels, generating invoices
and analyzing business performance.

HIMS supports multiple store accounts, ensuring that
each store manages its own inventory, invoices and
financial records independently.

## Key Features

### User Authentication
- User registration and login
- Secure password hashing
- Session-based authentication
- Independent store accounts
- Account-level data isolation

### Inventory Management
- Add, view, edit and delete products
- Product search and categorization
- Stock replenishment
- Duplicate product validation
- Low-stock and out-of-stock monitoring

### Billing System
- Multi-product billing
- Automatic price and amount calculation
- Real-time stock availability display
- Automatic stock deduction
- Transaction-based invoice generation
- Stock quantity validation

### Invoice Management
- Automatically generated invoice numbers
- Printable sales invoices
- Invoice history
- Product and invoice ID search
- Date-based filtering
- Historical purchase and selling price preservation

### Profit Analysis
- Total sales revenue
- Total purchase cost
- Gross profit calculation
- Profit margin calculation
- Total transactions and units sold
- Financial comparison charts
- Daily, monthly and custom date reports

### Dashboard
- Inventory statistics
- Low-stock alerts
- Revenue and profit summaries
- Quick access to management modules
- Responsive user interface

## Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, Django |
| Database | SQLite |
| Authentication | Django Authentication |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

## System Architecture

The application follows Django's Model-View-Template
(MVT) architecture.

- Model: Manages database structure and relationships.
- View: Handles requests, validation and business logic.
- Template: Displays the user interface.
- Database: Stores users, products, invoices and sales.

## Database Entities

The system uses four primary entities:

- User: Stores account and authentication information.
- Product: Stores product and inventory information.
- Invoice: Stores billing transaction information.
- Sale: Stores individual invoice items, quantities,
  historical prices and profit.

## Project Structure

```text
Hardware-Inventory-Management-System/
|
|-- hims/
|   |-- migrations/
|   |-- static/
|   |-- templates/
|   |-- admin.py
|   |-- apps.py
|   |-- forms.py
|   |-- models.py
|   |-- views.py
|
|-- miniproject/
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   |-- wsgi.py
|
|-- .gitignore
|-- manage.py
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/masterM-cyber/Hardware-Inventory-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Hardware-Inventory-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```cmd
.venv\Scripts\activate
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

### 8. Open the application

Visit:

http://127.0.0.1:8000/

Register a new store account to begin using HIMS.

## Security and Data Integrity

- Django authentication and password hashing
- Login-protected application pages
- Account-based record ownership
- CSRF protection
- Server-side form validation
- Atomic database transactions during billing
- Protection against deletion of products referenced
  in historical sales

## Version History

### Version 1.0
- Core inventory management
- Multi-product billing
- Invoice generation and history
- Profit analysis
- Multi-account architecture

### Version 2.0
- Complete user interface redesign
- Improved dashboard
- Modern inventory management interface
- Redesigned billing and printable invoices
- Enhanced financial reporting
- Improved responsive layouts
- Validation and portability fixes

## Current Limitations

- Designed primarily for local academic demonstration.
- Uses SQLite as the database.
- Historical invoices reflect current product names.
- Does not generate GST-compliant tax invoices.
- Production security configuration is not implemented.
- Automated regression test coverage is not implemented.

## Future Enhancements

- Barcode scanning
- Supplier management
- Customer management
- GST-compliant invoicing
- PDF and Excel report exports
- PostgreSQL database integration
- Automated testing
- Secure cloud deployment

## Academic Information

Project: Hardware Inventory Management System

Institution: Government Engineering College, Karwar

Department: Computer Science and Engineering

Semester: Fifth Semester

Project Type: Mini Project

Academic Year: 2026-2027

---

HIMS 2.0 — Simplifying inventory, billing and
business management.
