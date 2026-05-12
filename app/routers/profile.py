from fastapi import APIRouter, Request, Depends, HTTPException
from fastapi.templating import Jinja2Templates
from app.services.analytics_scraping import get_fear_greed_index, get_crypto_data, get_cmc_fear_greed_index
import os

from app.core.security import get_current_user
from app.services.user_service import get_user_from_db

router = APIRouter()

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
templates = Jinja2Templates(directory="app/templates")


@router.get("/profile")
def profile(
    request: Request,
    current_user: str = Depends(get_current_user)
):
    user_data = get_user_from_db(current_user)

    index_data = get_cmc_fear_greed_index("99acd3822b014056b60c3e0b4bb5e622")

    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    
    print(index_data)
    
    return templates.TemplateResponse(
        "profile.html",
        {
            "request": request,
            "user": user_data, 
            "index_data" : index_data,
        }
    )

