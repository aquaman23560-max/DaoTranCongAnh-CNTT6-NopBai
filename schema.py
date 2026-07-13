from pydantic import BaseModel, Field

class ProductsSchemaDTO(BaseModel):
    product_name: str
    category: str
    price: float
    stock_quantity: int