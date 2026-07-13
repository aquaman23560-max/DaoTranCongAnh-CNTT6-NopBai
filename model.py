from database import base
from sqlalchemy import Column, String, Integer, Float

class StoreModel(base):
    __tablename__ = "products"

    id = Column(Integer, primary_key= True, autoincrement= True)
    product_name = Column(String(100), nullable= False)
    category = Column(String(100), nullable= False)
    price = Column(Float, nullable= False)
    stock_quantity = Column(Integer, nullable= False)