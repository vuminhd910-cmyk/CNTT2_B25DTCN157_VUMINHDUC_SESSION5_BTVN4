from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str = Field(..., min_length=1, description="Mã sản phẩm không được để trống")
    name: str = Field(..., min_length=1, description="Tên sản phẩm không được để trống")
    price: int = Field(..., gt=0, description="Giá bán phải lớn hơn 0")
    stock: int = Field(..., ge=0, description="Số lượng tồn kho phải lớn hơn hoặc bằng 0")

@app.put("/products/{product_id}")
def update_product(product_id: int, payload: ProductUpdate):
    
   
    target_product = None
    for p in products:
        if p["id"] == product_id:
            target_product = p
            break  
    
    if not target_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Product not found"
        )
        
    is_code_duplicated = any(
        p["code"] == payload.code and p["id"] != product_id 
        for p in products
    )
    if is_code_duplicated:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Product code already exists"
        )
        
    target_product["code"] = payload.code
    target_product["name"] = payload.name
    target_product["price"] = payload.price
    target_product["stock"] = payload.stock
    
   
    return target_product 
# input bài toán : 
# path parameter : product_Id 
# request body: chứa các thông tin mới của sản phẩm 
# code : mã sản phẩm mới
# name: tên sản phẩm mới 
# price: giá sản phẩm mới 
# stock: số lượng tồn kho mới 