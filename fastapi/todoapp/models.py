from todoapp.database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey

# Base not BaseModel
class Todos(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    completed = Column(Boolean)

    # --- Add this helper method ---
    def update_from_request(self, todo_request):
        self.title = todo_request.title
        self.description = todo_request.description
        self.priority = todo_request.priority
        self.completed = todo_request.completed


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    user_name = Column(String, unique=True)
    first_name = Column(String)
    last_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String)
