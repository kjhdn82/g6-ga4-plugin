"""GA4 관리자 라우터"""
from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from core.database import get_db
from core.template import AdminTemplates
from core.plugin import get_admin_plugin_menus, get_all_plugin_module_names
from lib.common import get_admin_menus, get_client_ip
from ..models import GA4Config
from ..plugin_config import TEMPLATE_PATH, DEFAULT_CONFIG, admin_router_prefix, module_name

templates = AdminTemplates()

# 템플릿 전역 변수 설정
templates.env.globals["admin_menus"] = get_admin_menus()
templates.env.globals["getattr"] = getattr
templates.env.globals["get_admin_plugin_menus"] = get_admin_plugin_menus
templates.env.globals["get_client_ip"] = get_client_ip
templates.env.globals["get_all_plugin_module_names"] = get_all_plugin_module_names

admin_router = APIRouter(prefix=admin_router_prefix, tags=[module_name + '_admin'])


@admin_router.get("/ga4/config")
async def ga4_config_form(request: Request, db: Session = Depends(get_db)):
    """GA4 설정 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "2"
    
    config = db.query(GA4Config).first()
    
    if not config:
        config = GA4Config(**DEFAULT_CONFIG)
        db.add(config)
        db.commit()
        db.refresh(config)
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/config.html",
        {
            "request": request,
            "config": config,
        }
    )


@admin_router.post("/ga4/config")
async def ga4_config_update(
    request: Request,
    ga4_enabled: bool = Form(False),
    ga4_measurement_id: str = Form(""),
    ga4_debug_mode: bool = Form(False),
    db: Session = Depends(get_db)
):
    """GA4 설정 저장"""
    config = db.query(GA4Config).first()
    
    if not config:
        config = GA4Config()
        db.add(config)
    
    config.ga4_enabled = ga4_enabled
    config.ga4_measurement_id = ga4_measurement_id.strip()
    config.ga4_debug_mode = ga4_debug_mode
    
    db.commit()
    
    return RedirectResponse(url="/admin/ga4/config?saved=1", status_code=303)


@admin_router.get("/ga4/dashboard")
async def ga4_dashboard(request: Request, db: Session = Depends(get_db)):
    """GA4 통계 대시보드"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "1"
    
    config = db.query(GA4Config).first()
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/dashboard.html",
        {
            "request": request,
            "config": config,
        }
    )
