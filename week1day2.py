import sqlite3
import pandas as pd

# Setup in-memory database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Create two related tables: customers and orders
cursor.execute('''
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
)
''')

cursor.execute('''
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount DECIMAL(10, 2)
)
''')

# Insert sample data (Note: Priya has no orders; order 105 has no matching customer)
cursor.executemany("INSERT INTO customers VALUES (?, ?, ?)", [
    (1, 'Aarav', 'Bengaluru'),
    (2, 'Meera', 'Mumbai'),
    (3, 'Rohan', 'Bengaluru'),
    (4, 'Priya', 'Delhi')
])

cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [
    (101, 1, 'Laptop', 85000),
    (102, 1, 'Mouse', 1500),     # Aarav has 2 orders (will cause duplicate customer rows)
    (103, 2, 'Phone', 45000),
    (104, 3, 'Tablet', 32000),
    (105, 99, 'Headphones', 8000) # Orphan order (customer_id 99 doesn't exist)
])
conn.commit()

# ==========================================
# TASK 1: ALL FOUR JOIN TYPES (with aliases)
# ==========================================

# 1. INNER JOIN: Only rows with matching customer_id in both tables
q_inner = pd.read_sql("""
    SELECT c.name, c.city, o.product, o.amount
    FROM customers AS c
    INNER JOIN orders AS o ON c.customer_id = o.customer_id
""", conn)
print("--- INNER JOIN ---\n", q_inner)

# 2. LEFT JOIN: All customers, plus their orders (Priya shows NaN)
q_left = pd.read_sql("""
    SELECT c.name, c.city, o.product, o.amount
    FROM customers AS c
    LEFT JOIN orders AS o ON c.customer_id = o.customer_id
""", conn)
print("\n--- LEFT JOIN ---\n", q_left)

# 3. RIGHT JOIN: All orders, plus matching customers (Order 105 shows NaN for name)
q_right = pd.read_sql("""
    SELECT c.name, c.city, o.order_id, o.product, o.amount
    FROM customers AS c
    RIGHT JOIN orders AS o ON c.customer_id = o.customer_id
""", conn)
print("\n--- RIGHT JOIN ---\n", q_right)

# 4. FULL OUTER JOIN: All customers and all orders (matches + unmatched from both)
q_full = pd.read_sql("""
    SELECT c.name, c.city, o.order_id, o.product, o.amount
    FROM customers AS c
    FULL OUTER JOIN orders AS o ON c.customer_id = o.customer_id
""", conn)
print("\n--- FULL OUTER JOIN ---\n", q_full)

# ==========================================
# TASK 2: FIXING DUPLICATE ROWS FROM JOINS
# ==========================================
# Problem: Because Aarav (id=1) has 2 orders, joining customers -> orders
# duplicates Aarav's name if we only want a list of active buyers.

# Duplicate output (Aarav appears twice):
q_dup = pd.read_sql("""
    SELECT c.customer_id, c.name
    FROM customers AS c
    INNER JOIN orders AS o ON c.customer_id = o.customer_id
""", conn)
print("\n--- DUPLICATE ROWS (BEFORE FIX) ---\n", q_dup)

# Fix 1: Use DISTINCT to get unique customers who placed an order
q_fix_distinct = pd.read_sql("""
    SELECT DISTINCT c.customer_id, c.name
    FROM customers AS c
    INNER JOIN orders AS o ON c.customer_id = o.customer_id
""", conn)
print("\n--- FIXED WITH DISTINCT ---\n", q_fix_distinct)

# Fix 2: Use GROUP BY to aggregate multiple orders into one row per customer
q_fix_groupby = pd.read_sql("""
    SELECT c.customer_id, c.name, COUNT(o.order_id) AS total_orders, SUM(o.amount) AS total_spent
    FROM customers AS c
    INNER JOIN orders AS o ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.name
""", conn)
print("\n--- FIXED WITH GROUP BY ---\n", q_fix_groupby)

# ==========================================
# TASK 3: SELF-JOIN (Same Table Condition)
# ==========================================
# Find pairs of different customers who live in the same city
q_self = pd.read_sql("""
    SELECT c1.name AS customer_1, c2.name AS customer_2, c1.city
    FROM customers AS c1
    INNER JOIN customers AS c2 
        ON c1.city = c2.city 
        AND c1.customer_id < c2.customer_id
""", conn)
print("\n--- SELF-JOIN (SAME CITY) ---\n", q_self)

conn.close()