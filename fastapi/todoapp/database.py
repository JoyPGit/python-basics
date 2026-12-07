from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, declarative_base

SQL_ALCHEMY_DATABASE_URL = "sqlite:///./todos.db"

Base = declarative_base()
# allow one thread to communicate
engine = create_engine(SQL_ALCHEMY_DATABASE_URL, connect_args = {"check_same_thread": False})
# understand these
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# engine and Base haven't even been created yet