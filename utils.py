"""GA4 유틸리티 함수"""
from sqlalchemy.orm import Session
from core.database import DBConnect
from .models import GA4Config


def get_ga4_script() -> str:
    """GA4 추적 스크립트 HTML 반환"""
    try:
        with DBConnect().sessionLocal() as db:
            config = db.query(GA4Config).first()
            
            if not config or not config.ga4_enabled or not config.ga4_measurement_id:
                return ""
            
            measurement_id = config.ga4_measurement_id
            debug_mode = config.ga4_debug_mode
            debug_param = ", { 'debug_mode': true }" if debug_mode else ""
            
            return f"""
<!-- Google Analytics 4 (g6_ga4 plugin) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={measurement_id}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{measurement_id}'{debug_param});
</script>
"""
    except Exception as e:
        print(f"GA4 Script Error: {e}")
        return ""


def get_ga4_config_dict() -> dict:
    """GA4 설정을 딕셔너리로 반환"""
    try:
        with DBConnect().sessionLocal() as db:
            config = db.query(GA4Config).first()
            
            if not config:
                return {
                    "enabled": False,
                    "measurement_id": "",
                    "script": ""
                }
            
            return {
                "enabled": config.ga4_enabled,
                "measurement_id": config.ga4_measurement_id if config.ga4_enabled else "",
                "script": get_ga4_script() if config.ga4_enabled else ""
            }
    except Exception as e:
        print(f"GA4 Config Error: {e}")
        return {"enabled": False, "measurement_id": "", "script": ""}
