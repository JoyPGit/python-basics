from database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey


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
        self.complete = todo_request.complete