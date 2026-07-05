from sqlalchemy import create_engine
from sqlalchemy.orm import create_session, declarative_base

Base = declarative_base()

engine = create_engine(url="mysql+mysqldb://root:root@localhost/health_appointment")

def get_db():
    db = create_session(engine, autoflush=False, autocommit=False)
    try:
        yield db
    finally:
        db.close()