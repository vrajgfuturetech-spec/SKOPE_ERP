from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.db import models
from app.api.dependencies import get_current_user
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

# Schemas
class TemplateCreate(BaseModel):
    name: str
    type: models.TemplateType
    subject: str | None = None
    content: str
    preview_url: str | None = None

class TemplateUpdate(BaseModel):
    name: str | None = None
    subject: str | None = None
    content: str | None = None
    preview_url: str | None = None
    is_active: bool | None = None

class TemplateResponse(BaseModel):
    id: int
    store_id: int
    name: str
    type: str
    subject: str | None
    content: str
    preview_url: str | None
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

@router.get("/", response_model=List[TemplateResponse])
def get_templates(
    skip: int = 0,
    limit: int = 100,
    type: str = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Get all message templates"""
    query = db.query(models.MessageTemplate)
    
    # Filter by store
    if current_user.role != models.UserRole.SUPER_ADMIN:
        query = query.filter(models.MessageTemplate.store_id == current_user.store_id)
    
    # Filter by type
    if type:
        query = query.filter(models.MessageTemplate.type == type)
    
    # Only active templates
    query = query.filter(models.MessageTemplate.is_active == True)
    
    templates = query.order_by(models.MessageTemplate.created_at.desc()).offset(skip).limit(limit).all()
    return templates

@router.get("/{template_id}", response_model=TemplateResponse)
def get_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Get template by ID"""
    template = db.query(models.MessageTemplate).filter(models.MessageTemplate.id == template_id).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template not found"
        )
    
    # Check permissions
    if current_user.role != models.UserRole.SUPER_ADMIN:
        if template.store_id != current_user.store_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
    
    return template

@router.post("/", response_model=TemplateResponse)
def create_template(
    template: TemplateCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Create a new message template"""
    try:
        # Determine store_id
        store_id = current_user.store_id if current_user.role != models.UserRole.SUPER_ADMIN else current_user.store_id
        
        if not store_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Store ID is required"
            )
        
        db_template = models.MessageTemplate(
            store_id=store_id,
            name=template.name,
            type=template.type,
            subject=template.subject,
            content=template.content,
            preview_url=template.preview_url,
            is_active=True,
            created_by=current_user.id
        )
        
        db.add(db_template)
        db.commit()
        db.refresh(db_template)
        
        return db_template
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create template: {str(e)}"
        )

@router.put("/{template_id}", response_model=TemplateResponse)
def update_template(
    template_id: int,
    template_update: TemplateUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Update template"""
    template = db.query(models.MessageTemplate).filter(models.MessageTemplate.id == template_id).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template not found"
        )
    
    # Check permissions
    if current_user.role != models.UserRole.SUPER_ADMIN:
        if template.store_id != current_user.store_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
    
    update_data = template_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(template, field, value)
    
    db.commit()
    db.refresh(template)
    
    return template

@router.delete("/{template_id}")
def delete_template(
    template_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Delete a template (soft delete by setting is_active=False)"""
    template = db.query(models.MessageTemplate).filter(models.MessageTemplate.id == template_id).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template not found"
        )
    
    # Check permissions
    if current_user.role != models.UserRole.SUPER_ADMIN:
        if template.store_id != current_user.store_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
    
    # Soft delete
    template.is_active = False
    db.commit()
    
    return {"message": "Template deleted successfully"}
