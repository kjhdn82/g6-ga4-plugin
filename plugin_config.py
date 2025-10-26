"""Google Analytics 4 플러그인 설정"""
import os

# module_name은 플러그인 폴더 이름
module_name = os.path.basename(os.path.dirname(os.path.realpath(__file__)))

# 라우터 prefix
router_prefix = "/ga4"
admin_router_prefix = ""  # 관리자는 빈 문자열 (이미 /admin이 붙어있음)

# 템플릿 경로
TEMPLATE_PATH = f"{module_name}/templates"

# 관리자 메뉴
admin_menu = {
    f"{module_name}": [
        {
            "name": "GA4 Analytics",
            "url": "",
            "tag": "",
        },
        {
            "id": module_name + "1",
            "name": "통계 대시보드",
            "url": "/ga4/dashboard",  # /admin은 자동으로 붙음
            "tag": "ga4_dashboard",
        },
        {
            "id": module_name + "2",
            "name": "GA4 설정",
            "url": "/ga4/config",  # /admin은 자동으로 붙음
            "tag": "ga4_config",
        },
    ]
}

# 기본 설정
DEFAULT_CONFIG = {
    "ga4_enabled": False,
    "ga4_measurement_id": "",
    "ga4_debug_mode": False,
}
