from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.exc import SQLAlchemyError

# MySQL Database URL (TiDB Cloud)
DATABASE_URL = "mysql+mysqlconnector://3H8DuWkHfSU5MCy.root:qbosZVLwpuLM9AoU@gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000/test"

try:
    engine = create_engine(DATABASE_URL, echo=True)
    # Test the connection
    with engine.connect() as conn:
        pass
except SQLAlchemyError as e:
    raise RuntimeError(f"Failed to connect to database: {str(e)}")

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    except SQLAlchemyError as e:
        db.rollback()
        raise ValueError(f"Database session error: {str(e)}")
    finally:
        db.close()

