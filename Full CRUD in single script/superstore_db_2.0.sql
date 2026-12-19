-- 1. Create and select the database
CREATE DATABASE superstore_db;
USE superstore_db;

-- 2. Create the Customers table
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    city VARCHAR(50),
    segment VARCHAR(30)
);

-- 3. Create the Products table
CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    stock_quantity INT DEFAULT 0
);

-- 4. Create the Orders table (linked to Customers and Products)
CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    product_id INT NOT NULL,
    order_date DATE NOT NULL,
    quantity INT NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- 5. Insert sample values into Customers
INSERT INTO customers (customer_name, email, city, segment) VALUES
('Aarav Sharma', 'aarav.sharma@email.com', 'Mumbai', 'Consumer'),
('Priya Patel', 'priya.patel@email.com', 'Pune', 'Corporate'),
('Rohan Deshmukh', 'rohan.d@email.com', 'Kolhapur', 'Home Office'),
('Sneha Nair', 'sneha.nair@email.com', 'Bengaluru', 'Consumer'),
('Vikram Singh', 'vikram.singh@email.com', 'Delhi', 'Corporate');

-- 6. Insert sample values into Products
INSERT INTO products (product_name, category, price, stock_quantity) VALUES
('Ergonomic Office Chair', 'Furniture', 180.00, 25),
('Wireless Mechanical Keyboard', 'Technology', 75.50, 50),
('27-inch LED Monitor', 'Technology', 240.00, 15),
('Standing Desk', 'Furniture', 320.00, 10),
('Spiral Notebook Pack (5 pcs)', 'Office Supplies', 12.00, 120);

-- 7. Insert sample values into Orders
INSERT INTO orders (customer_id, product_id, order_date, quantity, total_amount) VALUES
(1, 2, '2026-11-05', 2, 151.00),
(2, 1, '2026-11-12', 1, 180.00),
(3, 5, '2026-11-18', 4, 48.00),
(4, 3, '2026-12-01', 1, 240.00),
(5, 4, '2026-12-10', 2, 640.00);


