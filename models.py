"""Google Analytics 4 데이터베이스 모델"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from core.database import DBConnect
from core.models import Base


class GA4Config(Base):
    """GA4 설정 테이블"""
    __tablename__ = DBConnect().table_prefix + "ga4_config"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    ga4_enabled = Column(Boolean, default=False, nullable=False)
    ga4_measurement_id = Column(String(50), nullable=False, default="")
    ga4_debug_mode = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
