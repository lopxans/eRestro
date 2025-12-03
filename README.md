E-Restaurant – Online Food Ordering & Management System

E-Restaurant is a fully featured online restaurant management and food-ordering system built using Django.
This project includes a complete user flow—from browsing menus to placing orders—with an admin/staff workflow for managing orders, notifications, and customer interactions.
The system is designed with modular Django apps, clean folder structure, and reusable templates for easy scaling and customization.

⭐ Core Features
🔐 User Accounts

User registration & login system

Profile management

Secure authentication using Django’s built-in auth

Password reset & update functionality

📞 Contact Module

Contact/feedback form

Messages stored in database

Admin can view, filter, and manage user messages

⚙️ Core App

Handles main project config & shared utilities

Global context processors

Base URLs, homepage & common logic

🍽️ Menu System

Dynamic menu management

Categories, food items, pricing & availability

Users can browse menu items

Search bar for filtering food items

Menu items displayed with clean UI templates

🔔 Notification System

Real-time notification feature for users & staff

New order alerts

Order status updates (Placed → Processing → Ready → Delivered)

Admin/staff notification panel

🛒 Order Management

Add to cart

Place an order

Track order status

Admin/staff dashboard for managing orders

Accept, reject, update order status

Templates and static files are kept in the base folder for easy access and reuse across apps.

Uses Django’s template inheritance with a clean base.html.

🔍 Search Functionality

Search bar available on menu page

Users can quickly find food items

Search filters using item name, category, or description

Fast & optimized Django query filtering

🖥️ Admin / Superuser Capabilities

Manage menu items

Manage categories

View and manage all orders

Access all contact messages

View user list

Manage notifications

Full control over the system

🚀 Tech Stack

Backend: Django

Frontend: HTML, CSS, Bootstrap

Database: SQLite/PostgreSQL

Template System: Django Template Engine

Authentication: Django Auth

📦 How to Run the Project
# 1. Clone the project
git clone <your-repo-link>

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply migrations
python manage.py migrate

# 4. Run server
python manage.py runserver


Then open http://127.0.0.1:8000/
 in your browser.

✔️ Conclusion

E-Restaurant is a simple yet powerful online food ordering and restaurant management platform built with Django.
The project is easy to customize, extend, and deploy—perfect for learning or building real-world restaurant applications.
