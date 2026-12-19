import sqlite3
import os

DB_NAME = "Cafe.db"
#print(os.path.abspath(DB_NAME))

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()
    

def create_table():
    query = '''
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            name TEXT NOT NULL, 
            price REAL NOT NULL, 
            category TEXT, 
            stock INTEGER, 
            image TEXT
        )
        '''
        
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor() 
    cursor.execute(query)
    conn.commit()
    conn.close()

create_table()    
#=============================================================
    
def add_products(name, price, category, stock, image):
    query = '''
        INSERT INTO products (name, price, category, stock, image)
        VALUES(?, ?, ?, ?, ?)
    '''
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor() 
    cursor.execute(query, (name, price, category, stock, image))
    conn.commit()
    conn.close()

#add_products("Latte", 270000, "Coffee", 20, "https://unsplash.com/s/photos/latte")
#add_products("Cappuccino", 320000, "Coffee", 50, "https://stock.adobe.com/search?k=cappuccino") 
#=============================================================

def get_all_products():
    query = "SELECT * FROM products"
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query).fetchall()
    conn.close()
    return row


#print(get_all_products())    
#=============================================================

def get_products_by_id(id):
    query = "SELECT * FROM products WHERE id = ?"
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (id, )).fetchone()
    conn.close()
    return row
#print(get_products_by_id(1))
#=============================================================

def get_products_by_category(category):
    query = "SELECT * FROM products WHERE category = ?"
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (category, )).fetchall()
    conn.close()
    return row

#print(get_products_by_category("Coffee"))
#=============================================================

def search_products(name):
    query = "SELECT * FROM products WHERE name LIKE ?"
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (name, )).fetchall()
    conn.close()
    return row    

#print(search_products("Latte"))
#=============================================================

def update_products(id, name, price, category, stock, image):
    query = '''
    UPDATE products
    SET name = ?, price = ?, category = ?, 
        stock = ?, image = ?
    WHERE id = ?    
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (name, price, category, stock, image, id)).rowcount
    conn.commit()
    conn.close()
    print("Update rows: ", row)
    return row
    
#update_products(1, "Latte", 300000, "Coffee", 50, "https://unsplash.com/s/photos/latte")
#=============================================================

def delete_products(id):
    query = "DELETE FROM products WHERE id = ?"
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (id, ))
    conn.commit()
    conn.close()
    
#delete_products(2)    




#add_products("Mojito", 280000, "Cold drinks", 25, "https://www.saveur.com/article/wine-and-drink/mojito/")