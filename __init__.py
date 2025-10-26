# 패키지 외부에서 접근 가능한 모듈 목록
# "static" 폴더는 제외.

__all__ = [
    "admin",
    "user",
]

from .admin import register_admin_menu, register_admin_router
from .user import register_user_router


def register_plugin():
    """플러그인 활성화시 실행"""
    # 데이터베이스 테이블 생성
    from core.database import DBConnect
    from core.models import Base
    from .models import GA4Config
    
    try:
        Base.metadata.create_all(
            bind=DBConnect().engine,
            tables=[GA4Config.__table__],
            checkfirst=True
        )
        print("✅ GA4 Config table created successfully")
    except Exception as e:
        print(f"❌ GA4 Table Creation Error: {e}")
    
    # 라우터 등록
    register_admin_router()
    register_user_router()


def unregister_plugin():
    """플러그인 비활성화시 실행"""
    pass
