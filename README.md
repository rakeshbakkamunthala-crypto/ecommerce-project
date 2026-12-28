# Fashion Store – E-Commerce Web Application

## Project Overview
Fashion Store is a Django-based e-commerce web application developed using Python and MySQL. It allows users to browse fashion products, select product variants, manage their wishlist and shopping cart, and place orders online.

## Technologies Used
- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** MySQL
- **Image Handling:** Pillow
- **Development Environment:** Visual Studio Code

## Features
- User Registration and Login
- Fashion Product Catalog
- Product Images and Descriptions
- Product Variants (Size and Color)
- Product Search
- Category Filtering
- Add to Wishlist and Remove from Wishlist
- Shopping Cart Management
- Quantity and Stock Validation
- Checkout with Cash on Delivery (COD)
- Order History
- Order Details
- Django Admin Panel for Product and Order Management

## Project Structure
```text
ecommerce-project/
│
├── ecommerce/
├── media/
├── shop/
│   ├── migrations/
│   ├── templates/
│   │   └── shop/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── store/
├── venv/
├── venv312/
├── manage.py
├── .gitignore
└── README.md
```

## Database
MySQL is used to store application data, including:
- User accounts
- Product information
- Categories
- Product variants
- Shopping cart items
- Wishlist items
- Customer orders

## How to Run the Project

1. Clone or download the project.
2. Open the project folder in Visual Studio Code.
3. Activate the Python virtual environment.
4. Install the required dependencies.
5. Configure the MySQL database in Django settings.
6. Run database migrations.
7. Start the Django development server.

```bash
python manage.py migrate
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Project Purpose
This project was developed as part of a Python Full Stack Development internship to gain practical experience in Django web development, database integration, user authentication, and e-commerce application development.

## Developer
**Rakesh Bakkamunthala**

B.Tech – Computer Science and Engineering (2028 Batch)  
Cyber Security and Blockchain Technology  
PACE Institute of Technology and Sciences
## Internship Task Details

- **Company:** Data Alcott Systems
- **Internship:** Remote Python Full Stack
- **Task ID:** PY-EC-004
- **Student Code:** DAS-EC-004
- **Task:** Fashion E-Commerce Store

## Project Links

## Project Links

- **GitHub Repository:** https://github.com/rakeshbakkamunthala-crypto/ecommerce-project
- **YouTube Demo Video:** https://youtu.be/fmmRcm7dUrg
- **Task Submission Blog:** https://www.freeinternships.in/blog/
- **Internship Task Instructions:** [Fashion E-Commerce Store – PY-EC-004](YOUR_TASK_PAGE_URL)

## Implementation Note

This project is implemented using Django and MySQL. The original task specifies FastAPI. This repository documents the Django implementation and its completed features; acceptance of the framework difference has not been confirmed.