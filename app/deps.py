
from fastapi import Depends, HTTPException
from app.models import Role

def admin_only(current_user):
    if current_user.role != Role.ADMIN:
        raise HTTPException(status_code=403, detail="Admin access required")
