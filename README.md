# MultiShop - Multi-Vendor E-Commerce Platform

A simple Django-based multi-vendor e-commerce platform that allows multiple sellers to manage their products, inventory, and orders through a unified system.

## Features

### Customer Features
- User registration and authentication (Sign up, Login, Logout)
- Browse products from multiple vendors
- View product details
- Add products to shopping cart
- Place orders with shipping address
- View order history and order details

### Vendor Features
- Vendor registration and approval system
- Vendor dashboard
- Add, edit, and delete products
- Manage product inventory (stock levels)
- View all vendor products in one place

### Admin Features
- Approve vendor registrations
- Manage all users, vendors, products, and orders
- Monitor platform activity

## Technology Stack
- Python 3.x
- Django 4.2.7
- SQLite (Database)
- Pillow (Image handling)

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 4. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage Guide

### For Customers:
1. Sign up for an account at `/accounts/signup/`
2. Login at `/accounts/login/`
3. Browse products at `/products/`
4. Add products to cart and checkout
5. View your orders at `/orders/`

### For Vendors:
1. Sign up for a user account first
2. Register as a vendor at `/vendors/register/`
3. Wait for admin approval
4. Once approved, access your vendor dashboard at `/vendors/dashboard/`
5. Add and manage your products
6. Products will appear on the platform for customers to purchase

### For Admins:
1. Login to admin panel at `/admin/`
2. Approve vendor registrations in the Vendors section
3. Manage all platform content

## Project Structure

```
multishop/
├── accounts/           # User authentication app
├── vendors/            # Vendor management app
├── products/           # Product management app
├── orders/             # Order and cart management app
├── templates/          # HTML templates
├── static/             # Static files (CSS, JS, images)
├── media/              # User uploaded files (product images)
├── multishop/          # Main project settings
├── manage.py           # Django management script
└── requirements.txt    # Python dependencies
```

## Key Models

- **User**: Built-in Django user model for authentication
- **Vendor**: Stores vendor information linked to user account
- **Product**: Product details including name, price, stock, images
- **Order**: Customer orders with status tracking
- **OrderItem**: Individual items within an order

## Notes

- This is a simple implementation meant for learning and demonstration
- For production use, consider adding:
  - Payment gateway integration
  - Email notifications
  - Advanced search and filtering
  - Product categories
  - Reviews and ratings
  - More robust security measures
  - Environment-based configuration
  - Production-grade database (PostgreSQL)

## License

This project is created for educational purposes.
