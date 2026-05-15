from sqlalchemy import Column, String, Integer, Boolean, BigInteger, DateTime, ForeignKey
from datetime import datetime

from app.db.database import Base

class UsageLog(Base):
    __tablename__= "usage_logs"
    id= Column(Integer, primary_key= True, index= True)
    user_id= Column(BigInteger,ForeignKey("users.id") ,nullable= False)
    action= Column(String)
    created_at= Column(DateTime, default= datetime.utcnow)