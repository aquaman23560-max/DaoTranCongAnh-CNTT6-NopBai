from fastapi import FastAPI, HTTPException,Depends, status
from sqlalchemy import text
from sqlalchemy.orm import Session
from database import get_db, engine, base
import store_service
from schema import ProductsSchemaDTO

app = FastAPI()

base.metadata.create_all(bind=engine)

@app.get("/")
def connection_test(db: Session = Depends(get_db)):
    try:
        return{
            "message": "API đang chạy",
            "data": None
        }
    except HTTPException as e:
        raise HTTPException(status_code= 404, detail=f"lỗi kết nối {str(e)}")



@app.get("/products", tags=["products"], status_code= status.HTTP_200_OK)
def get_products(db: Session = Depends(get_db)):
    db_get = store_service.get_products(db)

    return{
        "statusCode": 200,
        "error": None,
        "message": "Lấy danh sách thành công",
        "data": db_get
    }

@app.post("/products", tags=["products"], status_code= status.HTTP_201_CREATED)
def create_product(pro: ProductsSchemaDTO, db: Session = Depends(get_db)):
    db_get = store_service.create_product(db, pro)

    return{
        "statusCode": 201,
        "error": None,
        "message": "Thêm dánh sách thành công",
        "data": db_get
    }

@app.get("/products/{product_id}", tags=["products"], status_code= status.HTTP_200_OK)
def get_products(pro_id: int ,db: Session = Depends(get_db)):
    db_get = store_service.get_product(db, pro_id)

    return{
            "statusCode": 200,
            "error": None,
            "message": "Lấy danh sách thành công",
            "data": db_get
        }

@app.put("/products/{product_id}", tags=["products"], status_code= status.HTTP_200_OK)
def update_product(pro_id: int, pro: ProductsSchemaDTO ,db: Session = Depends(get_db)):
    db_get = store_service.update_product(db,pro_id, pro)

    return{
            "statusCode": 200,
            "error": None,
            "message": "Cập nhập danh sách thành công",
            "data": db_get
        }

@app.delete("/products/{product_id}", tags=["products"], status_code=status.HTTP_200_OK)
def delete_product(pro_id: int,db: Session = Depends(get_db)):
    db_get = store_service.delete_product(db, pro_id)

    return{
            "statusCode": 200,
            "error": None,
            "message": "Xóa thành công",
            "data": db_get
        }

@app.get("/products", tags=["products"], status_code= status.HTTP_200_OK)
def find_product_by_category(n_cate: str,db: Session = Depends(get_db)):
    db_get = store_service.get_product_by_category(db, n_cate)

    return{
            "statusCode": 200,
            "error": None,
            "message": "Đã tìm thấy danh mục",
            "data": db_get
        }





