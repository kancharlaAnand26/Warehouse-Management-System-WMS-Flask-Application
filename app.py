import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# --- CONFIGURATION ---
# Initialize the Flask application
app = Flask(__name__)

# Set a secret key for session management (e.g., flash messages)
app.config['SECRET_KEY'] = 'a-very-secret-key'

# Configure the database URI for SQLite
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'wms.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the SQLAlchemy database extension
db = SQLAlchemy(app)


# --- DATABASE MODELS ---
# Defines the structure of the database tables

class Product(db.Model):
    """Product Model: Stores product information and current stock."""
    id = db.Column(db.Integer, primary_key=True)
    sku = db.Column(db.String(100), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    quantity = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f'<Product {self.name}>'

class Transaction(db.Model):
    """Transaction Model: Logs all stock movements."""
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # 'Inbound' or 'Outbound'
    quantity = db.Column(db.Integer, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Establish a relationship with the Product model
    product = db.relationship('Product', backref=db.backref('transactions', lazy=True))

    def __repr__(self):
        return f'<Transaction {self.id} - {self.type}>'


# --- WEB ROUTES ---
# Defines the application's pages and logic

@app.route('/')
def dashboard():
    """Dashboard: Displays all products and their stock levels."""
    products = Product.query.order_by(Product.name).all()
    return render_template('dashboard.html', products=products)

@app.route('/add_product', methods=['GET', 'POST'])
def add_product():
    """Page to add a new product to the database."""
    if request.method == 'POST':
        sku = request.form['sku']
        name = request.form['name']
        
        # Check if SKU already exists
        existing_product = Product.query.filter_by(sku=sku).first()
        if existing_product:
            flash('Product with this SKU already exists.', 'error')
            return redirect(url_for('add_product'))

        # Create new product and add to database
        new_product = Product(sku=sku, name=name, quantity=0)
        db.session.add(new_product)
        db.session.commit()
        flash(f'Product "{name}" added successfully!', 'success')
        return redirect(url_for('dashboard'))
        
    return render_template('add_product.html')

@app.route('/stock_movement/<int:product_id>/<string:movement_type>', methods=['POST'])
def stock_movement(product_id, movement_type):
    """Handles both inbound and outbound stock movements."""
    product = Product.query.get_or_404(product_id)
    try:
        quantity = int(request.form['quantity'])
        if quantity <= 0:
            flash('Quantity must be a positive number.', 'error')
            return redirect(url_for('dashboard'))
    except ValueError:
        flash('Invalid quantity entered.', 'error')
        return redirect(url_for('dashboard'))

    if movement_type == 'inbound':
        product.quantity += quantity
        transaction_type = 'Inbound'
        flash(f'Added {quantity} to {product.name}. New stock: {product.quantity}.', 'success')
    elif movement_type == 'outbound':
        if quantity > product.quantity:
            flash(f'Not enough stock for {product.name}. Only {product.quantity} available.', 'error')
            return redirect(url_for('dashboard'))
        product.quantity -= quantity
        transaction_type = 'Outbound'
        flash(f'Removed {quantity} from {product.name}. New stock: {product.quantity}.', 'success')
    else:
        flash('Invalid movement type.', 'error')
        return redirect(url_for('dashboard'))

    # Create a transaction record
    transaction = Transaction(product_id=product.id, type=transaction_type, quantity=quantity)
    db.session.add(transaction)
    db.session.commit()
    
    return redirect(url_for('dashboard'))

@app.route('/transactions')
def view_transactions():
    """Displays a log of all transactions."""
    transactions = Transaction.query.order_by(Transaction.timestamp.desc()).all()
    return render_template('transactions.html', transactions=transactions)


# --- MAIN EXECUTION ---
if __name__ == '__main__':
    # This block runs only when the script is executed directly
    with app.app_context():
        # Create the database tables if they don't exist
        db.create_all()
    # Run the Flask development server
    app.run(debug=True)