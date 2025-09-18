from sqlalchemy import create_engine,URL
from sqlalchemy.orm import declarative_base,sessionmaker
from .config import HOST, PORT, USER, PASSWORD, DB_NAME

url_create = URL.create(
    drivername="postgresql+psycopg2",
    username=USER,
    password=PASSWORD, 
    host=HOST,
    port=PORT,
    database=DB_NAME
)

engine = create_engine(url_create)

Base = declarative_base()

Session = sessionmaker(autoflush=True,autocommit = False,bind=engine)

def get_db():
    db = Session()
    
    try:
        yield db
    finally:
        db.close()