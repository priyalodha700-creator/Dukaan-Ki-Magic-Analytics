-- Supermarket Database Schema & Sample Data

CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS sales (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    category_id INTEGER,
    price REAL,
    quantity_sold INTEGER,
    sale_date TEXT,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- Insert Category Data
INSERT INTO categories (category_name) VALUES 
('Groceries'), 
('Electronics'), 
('Clothing');

-- Insert Transaction Data
INSERT INTO sales (product_name, category_id, price, quantity_sold, sale_date) VALUES
('Rice Bag 5kg', 1, 450.00, 12, '2026-08-01'),
('Wireless Mouse', 2, 850.00, 5, '2026-08-01'),
('Cotton T-Shirt', 3, 499.00, 8, '2026-08-02'),
('Wheat Flour 10kg', 1, 380.00, 15, '2026-08-02'),
('Bluetooth Headphones', 2, 1999.00, 3, '2026-08-03'),
('Denim Jeans', 3, 1299.00, 6, '2026-08-04'),
('Cooking Oil 1L', 1, 160.00, 25, '2026-08-05');
