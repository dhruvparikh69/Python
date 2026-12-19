CREATE DATABASE superstore_db;

USE superstore_db;

-- 1. CUSTOMERS TABLE 

CREATE TABLE IF NOT EXISTS customers (
	customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(255) NOT NULL,
    email VARCHAR(255),
    phone VARCHAR(255),
    city VARCHAR(255),
    state VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 2. CATEGORIES TABLE 

CREATE TABLE IF NOT EXISTS categories (
	category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(255) NOT NULL UNIQUE,
    description VARCHAR(255)
) ENGINE=InnoDB;

-- 3. PRODUCTS table 

CREATE TABLE IF NOT EXISTS products (
	product_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    sku VARCHAR(255) NOT NULL UNIQUE,
    unit_price DECIMAL(12, 2) NOT NULL,
    stock_qty INT NOT NULL DEFAULT 0,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    
    CONSTRAINT fk_products_category
		FOREIGN KEY (category_id)
		REFERENCES categories(category_id)
		ON UPDATE CASCADE
		ON DELETE RESTRICT,
        
	CONSTRAINT chk_product_price
		CHECK (unit_price >= 0),
	
    CONSTRAINT chk_product_stock
		CHECK (stock_qty >= 0)
) ENGINE=InnoDB;

-- 4. ORDERS TABLE 

CREATE TABLE IF NOT EXISTS orders (
	order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    order_status VARCHAR(255) NOT NULL DEFAULT 'Pending',
    subtotal DECIMAL(12, 2) NOT NULL DEFAULT 0,
    discount_percent DECIMAL(5, 2) NOT NULL DEFAULT 0,
    discount_amount DECIMAL(12, 2) NOT NULL DEFAULT 0,
    total_amount DECIMAL(12, 2) NOT NULL DEFAULT 0,
    
    CONSTRAINT fk_orders_customer
		FOREIGN KEY (customer_id)
		REFERENCES customers(customer_id)
		ON UPDATE CASCADE
		ON DELETE RESTRICT,
	
    CONSTRAINT chk_order_discount
		CHECK (discount_percent BETWEEN 0 AND 100),

	CONSTRAINT chk_order_status
		CHECK (order_status IN (
			'Pending', 'Processing',
			'Shipped', 'Delivered', 'Cancelled'
		))
) ENGINE=InnoDB;

-- 5. ORDER ITEMS TABLE
CREATE TABLE IF NOT EXISTS order_items (
	item_id INT AUTO_INCREMENT PRIMARY KEY,
	order_id INT NOT NULL,
	product_id INT NOT NULL,
	quantity INT NOT NULL,
	unit_price DECIMAL (12,2) NOT NULL,
	line_total DECIMAL (12,2) NOT NULL,

	CONSTRAINT fk_items_order
		FOREIGN KEY (order_id)
		REFERENCES orders (order_id)
		ON UPDATE CASCADE
		ON DELETE CASCADE,
		
	CONSTRAINT fk_items_product
		FOREIGN KEY (product_id)
		REFERENCES products (product_id)
		ON UPDATE CASCADE
		ON DELETE RESTRICT,

	CONSTRAINT uq_order_product
		UNIQUE (order_id, product_id),

	CONSTRAINT chk_item_quantity
		CHECK (quantity > 0),
	
    CONSTRAINT chk_item_price
		CHECK (unit_price >= 0 AND line_total >= 0)
) ENGINE=InnoDB;

INSERT IGNORE INTO categories
(category_name, description)
VALUES
('Furniture', 'Furniture and home products'),
('Office Supplies', 'Office and stationery products'),
('Technology', 'Computers and electronic products'),
('Home Appliances', 'Home electronic appliances');

INSERT IGNORE INTO customers
(customer_name, email, phone, city, state)
VALUES
('Rahul Sharma', 'rahul@gmail.com', '9876543210', 'Pune', 'Maharashtra'),
('Priya Patil', 'priya@gmail.com', '9876543211', 'Mumbai', 'Maharashtra'),
('Amit Desai', 'amit@gmail.com', '9876543212', 'Kolhapur', 'Maharashtra'),
('Sneha Joshi', 'sneha@gmail.com', '9876543213', 'Bangalore', 'Karnataka'),
('Rohan Kulkarni', 'rohan@gmail.com', '9876543214', 'Nashik', 'Maharashtra');

INSERT IGNORE INTO products
(category_id, product_name, sku, unit_price, stock_qty)
VALUES
(1, 'Office Chair', 'FUR001', 5500, 25),
(1, 'Wooden Table', 'FUR002', 8500, 15),
(2, 'Notebook Pack', 'OFF001', 250, 100),
(2, 'Printer Paper', 'OFF002', 450, 80),
(3, 'Wireless Mouse', 'TEC001', 799, 50),
(3, 'Laptop', 'TEC002', 65000, 10),
(4, 'Mixer Grinder', 'HOM001', 3500, 20);

SHOW TABLES;
	
SELECT * FROM customers;
SELECT * FROM categories;
SELECT * FROM products;

drop database superstore_db;