from model import StoreModel
from schema import ProductsSchemaDTO
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

def get_products(db: Session):
    return db.query(StoreModel).all()

def create_product(db: Session, pro: ProductsSchemaDTO):
    try:
        new_product = StoreModel(
            product_name = pro.product_name,
            category = pro.category,
            price = pro.price,
            stock_quantity = pro.stock_quantity
        )

        db.add(new_product)
        db.commit()
        db.refresh(new_product)

        return new_product
    except SQLAlchemyError:
        db.rollback()
        return{
            "statusCode": 404,
            "error": "Lỗi không xác định",
            "message": "Tạo danh sách không thành công",
            "data": None
        }
    
def get_product(db: Session, pro_id: int):
    try:
        get_db = db.query(StoreModel).filter(StoreModel.id == pro_id).first()

        if get_db == None:
            return{
                "statusCode": 404,
                "error": "Not Found",
                "message": "Không tìm thấy sản phẩm",
                "data": None
            }
        else:
            return get_db
    except SQLAlchemyError:
        return HTTPException(status_code= 404, detail="Not Found")

    
def update_product(db: Session, pro_id: int, pro: ProductsSchemaDTO):
        get_db =get_product(db, pro_id)

        if get_db:
            get_db.product_name = pro.product_name
            get_db.category = pro.category
            get_db.price = pro.price
            get_db.stock_quantity = pro.stock_quantity

            db.commit()
            db.refresh(get_db)

def delete_product(db: Session, pro_id: int):
    get_db = get_product(db, pro_id)

    if get_db:
        db.delete(get_db)
        db.commit()
        return db
    
def get_product_by_category(db: Session, n_cate: str):
    return db.query(StoreModel).filter(StoreModel.category.like(n_cate)).all()

    

    
