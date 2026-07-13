from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL ="mysql+pymysql://root:123456@localhost:3306/store_db"

engine = create_engine(DATABASE_URL)

class base(DeclarativeBase):
    pass

LocalSession = sessionmaker(
    autoflush= False,
    bind= engine
)

def get_db():
    try:
        db = LocalSession()
        yield db
    finally:
        db.close()