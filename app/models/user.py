from sqlalchemy import Column, Integer, BigInteger, String, Boolean, DateTime
from datetime import datetime

from app.db.database import Base

class User(Base):
    __tablename__= "users"

    id= Column(Integer, primary_key= True, index= True)
    chat_id= Column(BigInteger, unique= True, nullable= False)
    username= Column(String, nullable= True)
    is_active= Column(Boolean, default= False)
    created_at= Column(DateTime, default= datetime.utcnow)