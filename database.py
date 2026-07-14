from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DB_URL = 'mysql+pymysql://root:tiennamz@localhost:3306/ss16_db'


engine = create_engine(DB_URL)
Base = declarative_base()

LocalSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = LocalSession()
    try: 
        yield db
    finally:
        db.close()
        
Base.metadata.create_all(bind=engine)

