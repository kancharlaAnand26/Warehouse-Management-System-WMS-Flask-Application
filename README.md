Warehouse Management System (WMS) – Flask Application

Project Overview
Features
Add new products with SKU and name.
Track stock level per product in real-time.
Record inbound (“Add Stock”) and outbound (“Remove Stock”) movements.
Log every inventory transaction with timestamp.
Interactive dashboard for product overview.
Error handling for invalid actions.
git clone <repository-url>
cd <project-directory>
pip install flask flask_sqlalchemy
python app.py
By default, the app runs on http://127.0.0.1:5000/.
On first run, the SQLite database file (wms.db) will be created automatically in the project folder.
Technology Stack
Backend: Python 3, Flask, SQLAlchemy
Database: SQLite
Frontend: HTML (Jinja2 templates)
Setup & Deployment
1. Prerequisites
Python 3.x installed on your machine.
pip (Python package installer).
(Optional) A virtual environment for Python.
2. Clone the Repository
3. Install Dependencies
4. Run the Application
5. Database Initialization
Usage Instructions
Dashboard
View all products and their current stock quantities.
app.py # Flask application (main code)
templates/
dashboard.html # Product dashboard
add_product.html # Product creation form
transactions.html # Transaction log
wms.db # SQLite database (created at runtime)
Include screenshots of:
Add Product
Click "Add Product" (or navigate to /add_product).
Enter SKU and Name, submit to create product.
Stock Movement
From dashboard, select a product to:
Inbound: Add stock.
Outbound: Remove stock.
Transaction is logged automatically.
View Transactions
Go to /transactions page to see all stock movement logs, including date/time, type, and
quantity.
Project Structure
Screenshots
Dashboard (showing products and stocks)
Add Product page
Transaction Log
Troubleshooting
If package errors occur, ensure all dependencies are installed via pip.
When updating code, restart the Flask server.
For database issues, delete wms.db to reset (will erase all data).
This project is for educational/demo purposes only.
For further customization or issues, feel free to open an issue or discussion in the project
repository.
