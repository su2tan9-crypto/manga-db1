from sqlalchemy import Column,String,Integer
from db import Base

class Manga(Base):
    __tablename__="manga"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    genre = Column(String)
    image = Column(String)

