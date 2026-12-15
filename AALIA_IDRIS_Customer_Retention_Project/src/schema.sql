-- Lightweight relational model for the customer analytics project
CREATE TABLE customers (
    customer_id VARCHAR(12) PRIMARY KEY,
    city VARCHAR(40),
    signup_date DATE,
    acquisition_channel VARCHAR(30)
);

CREATE TABLE orders (
    order_id VARCHAR(12) PRIMARY KEY,
    customer_id VARCHAR(12) NOT NULL,
    order_date DATE NOT NULL,
    category VARCHAR(30),
    sales_channel VARCHAR(30),
    quantity INTEGER CHECK (quantity > 0),
    unit_price DECIMAL(12,2) CHECK (unit_price >= 0),
    discount_rate DECIMAL(5,2),
    order_status VARCHAR(20),
    net_revenue DECIMAL(14,2),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Example analytical query: monthly completed revenue
SELECT substr(order_date, 1, 7) AS month,
       SUM(net_revenue) AS monthly_revenue
FROM orders
WHERE order_status = 'Completed'
GROUP BY substr(order_date, 1, 7)
ORDER BY month;

-- Repeat customers: at least two completed orders
SELECT customer_id, COUNT(*) AS completed_orders
FROM orders
WHERE order_status = 'Completed'
GROUP BY customer_id
HAVING COUNT(*) >= 2;
