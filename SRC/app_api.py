from fastapi_offline import FastAPIOffline
import database

app = FastAPIOffline()

@app.get("/test")
def test():
    return {"message" : "Test successfully"}

@app.get("/")
def get_home():
    return {"message" : "Welcome to our Cafe"}


@app.get("/getall")
def get_all_products():
    products = database.get_all_products()
    return {"products" : products}


@app.get("/get-product/{id}")
def get_product_by_id(id:int):
    product = database.get_products_by_id(id)
    
    if product:
        return {"product" : product}
    else:
        return {"product" : "product not found"}
    
    
@app.get("/get-category/{category}")
def get_products_by_category(category:str):
    products = database.get_products_by_category(category)
    return {"products" : products}


@app.get("/search/{name}")
def search_products(name:str):
    products = database.search_products("%" + name + "%")
    return {"products" : products}


@app.post("/add-product")
def add_product(name:str, price:float, category:str, stock:int, image:str):
    database.add_products(name, price, category, stock, image)
    return {"message" : "Product added successfully"}


@app.put("/update-product")
def update_product(id:int, name:str, price:float, category:str, stock:int, image:str):
    result = database.update_products(id, name, price, category, stock, image)

    if result > 0:
        return {"message" : "Product updated successfully!"}
    else:
        return {"message" : "Product not found"}
    
    
@app.delete("/delete-product/{id}")
def delete_product_by_id(id:int):
    database.delete_products(id)
    return {"message" : "product deleted successfully"}