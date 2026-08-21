import sqlite3

DB_NAME = "inventory.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL
        )
    """
    )
    conn.commit()
    conn.close()


def add_product(name, category, quantity, price):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO products (name, category, quantity, price) VALUES (?, ?, ?, ?)",
        (name, category, quantity, price),
    )
    conn.commit()
    conn.close()
    print(f"Product '{name}' added successfully!")


def view_all_products():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    print("\n--- INVENTORY STOCK LIST ---")
    for row in rows:
        print(
            f"ID: {row[0]} | Name: {row[1]} | Category: {row[2]} | Stock: {row[3]} | Price: ₹{row[4]}"
        )
    conn.close()


def check_low_stock(threshold=5):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # SQL Filter Query for Low Stock Alert
    cursor.execute(
        "SELECT name, quantity, price FROM products WHERE quantity <= ?",
        (threshold,),
    )
    low_stock_items = cursor.fetchall()

    print(f"\n--- LOW STOCK ALERT (Quantity <= {threshold}) ---")
    if not low_stock_items:
        print("All items are sufficiently stocked.")
    else:
        for item in low_stock_items:
            print(
                f"⚠️ ALERT: {item[0]} | Remaining Stock: {item[1]} | Price: ₹{item[2]}"
            )

    conn.close()


if __name__ == "__main__":
    init_db()

    # Seed Sample Data
    add_product("Wireless Mouse", "Electronics", 15, 499.0)
    add_product("Mechanical Keyboard", "Electronics", 3, 2499.0)
    add_product("USB-C Cable", "Accessories", 2, 199.0)
    add_product("Laptop Stand", "Accessories", 10, 899.0)

    view_all_products()
    check_low_stock(threshold=5)
