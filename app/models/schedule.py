from sqlalchemy import Column, String, Integer, Boolean, BigInteger, DateTime, ForeignKey
from datetime import datetime

from app.db.database import Base

class Schedule(Base):
    __tablename__= "schedules"

    id= Column(Integer, primary_key= True, index= True)
    user_id= Column(BigInteger, ForeignKey("users.id"), nullable= False)
    title= Column(String, nullable= False)
    cron_time= Column(String, nullable= False)
    is_active= Column(Boolean, default= False)
    created_at= Column(DateTime, default= datetime.utcnow)
