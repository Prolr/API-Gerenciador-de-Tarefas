from sqlalchemy import DateTime, Column, Integer, String
from db.base_class import Base


class Task(Base):
    __tablename__ = "tb_task"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(50), nullable=False)
    prazo = Column(DateTime(timezone=True), nullable=False)

    responsavel = Column(String(80), nullable=False)
