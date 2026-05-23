from fastapi import APIRouter, Depends, HTTPException
from app.services.privacy_service import privacy_service
from app.middleware.auth import get_current_user

router = APIRouter()

@router.get("/user-data/{uid}")
def export_user_data(uid: str, user=Depends(get_current_user)):
    if user.get("uid") != uid and user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Forbidden")
    return privacy_service.export_user_data(uid)

@router.delete("/user-data/{uid}")
def delete_user_data(uid: str, user=Depends(get_current_user)):
    if user.get("uid") != uid and user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Forbidden")
    success = privacy_service.delete_user_data(uid)
    return {"success": success}

@router.get("/policy")
def get_privacy_policy():
    return {"policy": "Data is retained for 30 days. We minimize PII collection..."}
