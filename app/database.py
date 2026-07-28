import mysql.connector
from app.config import DB_CONFIG


def get_connection():
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS wishlist(
                   id INT PRIMARY KEY AUTO_INCREMENT,
                   title VARCHAR(255) NOT NULL,
                   type VARCHAR(50) NOT NULL,
                   status VARCHAR(50) NOT NULL DEFAULT 'Not Defined',
                   rating INT,
                   date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                   )
        """
        )
    conn.commit()
    conn.close()

def add_item(title,item_type, status=None, rating = None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO wishlist (title, type, status, rating) VALUES (%s, %s, %s, %s)",
                   (title,item_type,status or "wishlist", rating))
    conn.commit()
    conn.close()

def get_items():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, title, type, rating FROM wishlist")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_item_by_id(item_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM wishlist WHERE id = %s", (item_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def delete_item(item_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM wishlist WHERE id = %s", (item_id,))
    conn.commit()
    conn.close()

def update_item(item_id, status= None, rating = None):
    conn = get_connection()
    cursor = conn.cursor()

    if status is not None :
        cursor.execute("UPDATE wishlist SET status = %s WHERE id = %s",(status, item_id))

    if rating is not None:
        cursor.execute("UPDATE wishlist SET rating = %s WHERE id = %s",(rating, item_id))

    conn.commit()
    conn.close()

def get_item_search(item_type=None, status= None, search=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT id, title, type, rating FROM wishlist WHERE 1=1 "

    params =[]

    if item_type :
        query += "AND type =%s"
        params.append(item_type)

    if status:
        query+= "AND status=%s"
        params.append(status)

    if search:
        query += "AND title LIKE %s"
        params.append(f"%{search}%")

    cursor.execute(query, tuple(params))
    rows = cursor.fetchall()
    conn.close()
    return rows

    

