from fastapi import FastAPI,Request
from mockdata import products
app=FastAPI()
from ddos import ProductDTO
@app.get("/")
def home_page():
    return "Welcome to home page"
@app.get("/products")
def get_products():
    return products
@app.get("/products/{product_id}")
def get_one_products(product_id:int):
    product=None
    for onepro in products:
        if onepro.get("id")==product_id:
           return onepro        
    return{"Error":"product not found"}
@app.get("/greet")
def greet_user(name:str,age:int):
    return {
        "message":f"Hello {name}, your age is {age} ?"
    }
@app.get("/request")
def greet_user(request:Request):
    query_params=dict(request.query_params)
    print(query_params)
    return{
        "greet":f"hello {query_params.get("name")},your age is {query_params.get("age")}"
    }
@app.post("/create_product")
def create_product(product_data:ProductDTO):
    product_data=product_data.model_dump()
    products.append(product_data)
    return {"Status":"Product created successfully",
            "data":product_data}
#different types of http methods
# how ro validate 
# calling methods
@app.put("/update_product/{product_id}")
def update_product(product_data:ProductDTO,product_id:int):
    for index,onePro in enumerate(products):
        if onePro.get==product_id:
            products[index]=product_data.model_dump()
    return{"Message":"Product updated successfully","product":product_data}
@app.delete("/delete_product/{product_id}")
def delete_product(product_id):
    for index,onePro in enumerate(products):
            if onePro.get("id")==product_id:
                deleted_product=products.pop(index)
    return{"Message":"Product deleted successfully","product":deleted_product}
