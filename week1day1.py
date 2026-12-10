import sqlite3
import pandas as pd
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()


cursor.execute('''
CREATE TABLE sales (
id       INTEGER PRIMARY KEY,
product  TEXT,
region   TEXT,
amount   DECIMAL(10,2),
sale_date DATE,
quantity INTEGER,
discount DECIMAL(4,2)
)
''')
cursor.executemany("INSERT INTO sales VALUES (?,?,?,?,?,?,?)", [
(1,  'Laptop',     'North', 85000, '2026-01-15', 2, 0.05),
(2,  'Phone',      'South', 45000, '2026-02-20', 5, 0.10),
(3,  'Tablet',     'East',  32000, '2026-01-28', 3, 0.00),
(4,  'Laptop',     'West',  85000, '2026-03-10', 1, 0.15),
(5,  'Phone',      'North', 45000, '2026-02-05', 4, 0.05),
(6,  'Headphones', 'South',  8000, '2026-03-15',10, 0.00),
(7,  'Tablet',     'North', 32000, '2026-04-01', 2, 0.08),
(8,  'Laptop',     'East',  85000, '2026-01-20', 3, 0.10),
(9,  'Phone',      'West',  45000, '2026-04-18', 6, 0.00),
(10, 'Headphones', 'East',   8000, '2026-02-28', 8, 0.05),
(11, 'Tablet',     'South', 32000, '2026-03-22', 1, 0.12),
(12, 'Laptop',     'South', 85000, '2026-05-10', 2, 0.11),
])
conn.commit()
result = pd.read_sql("SELECT * FROM sales WHERE region = 'North'", conn)
print(result)

# 2. Comparison operator (>): High-value sales
q2 = pd.read_sql("SELECT * FROM sales WHERE amount > 40000", conn)
print("\nQuery 2:\n", q2)

# 3. WHERE with AND
q3 = pd.read_sql("SELECT * FROM sales WHERE region = 'South' AND amount >= 30000", conn)
print("\nQuery 3:\n", q3)

# 4. WHERE with OR
q4 = pd.read_sql("SELECT * FROM sales WHERE product = 'Laptop' OR product = 'Tablet'", conn)
print("\nQuery 4:\n", q4)

# 5. WHERE with NOT
q5 = pd.read_sql("SELECT * FROM sales WHERE NOT region = 'East'", conn)
print("\nQuery 5:\n", q5)

# 6. Combining AND + OR
q6 = pd.read_sql("SELECT * FROM sales WHERE (region = 'North' OR region = 'West') AND quantity >= 2", conn)
print("\nQuery 6:\n", q6)

# 7. LIKE operator (products starting with 'Head')
q7 = pd.read_sql("SELECT * FROM sales WHERE product LIKE 'Head%'", conn)
print("\nQuery 7:\n", q7)

# 8. IN operator
q8 = pd.read_sql("SELECT * FROM sales WHERE region IN ('North', 'South')", conn)
print("\nQuery 8:\n", q8)

# 9. BETWEEN operator
q9 = pd.read_sql("SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000", conn)
print("\nQuery 9:\n", q9)

# 10. IS NULL operator
q10 = pd.read_sql("SELECT * FROM sales WHERE discount IS NULL", conn)
print("\nQuery 10:\n", q10)

# Export one result set to CSV
q3.to_csv("south_high_value_sales.csv", index=False)

conn.close()