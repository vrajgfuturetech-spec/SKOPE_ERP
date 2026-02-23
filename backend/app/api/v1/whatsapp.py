"""
WhatsApp Cloud API Routes
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.db import models
from app.services.whatsapp import whatsapp_service
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

# Schemas
class MessageSend(BaseModel):
    to: str
    message: str

class BulkMessageSend(BaseModel):
    recipients: List[str]
    message: str

class TemplateMessageSend(BaseModel):
    to: str
    template_name: str
    language: str = "en"
    components: Optional[List[dict]] = None

class MediaMessageSend(BaseModel):
    to: str
    media_type: str  # image, video, document
    media_url: str
    caption: Optional[str] = None

# Routes
@router.post("/send")
async def send_whatsapp_message(
    message_data: MessageSend,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a WhatsApp text message
    
    Args:
        to: Recipient phone number (with country code, e.g., 919876543210)
        message: Message text to send
    """
    try:
        # Validate phone number
        if not whatsapp_service.validate_phone_number(message_data.to):
            raise HTTPException(status_code=400, detail="Invalid phone number format")
        
        # Send message
        result = whatsapp_service.send_message(
            message_data.to,
            message_data.message
        )
        
        # Log to database (only if we can find the customer)
        if result.get("success"):
            # Try to find customer by phone
            customer = db.query(models.Customer).filter(
                models.Customer.phone == message_data.to
            ).first()
            
            if customer:
                log = models.CampaignLog(
                    campaign_id=None,  # Direct message, not part of campaign
                    customer_id=customer.id,
                    status="sent"
                )
                db.add(log)
                db.commit()
        
        return {
            "success": result.get("success"),
            "message_id": result.get("message_id"),
            "to": result.get("to"),
            "status": result.get("status"),
            "note": result.get("note")
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send-bulk")
async def send_bulk_whatsapp_messages(
    bulk_data: BulkMessageSend,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send the same WhatsApp message to multiple recipients
    
    Args:
        recipients: List of phone numbers
        message: Message text to send
    """
    try:
        # Validate all phone numbers
        invalid_numbers = [
            num for num in bulk_data.recipients 
            if not whatsapp_service.validate_phone_number(num)
        ]
        
        if invalid_numbers:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid phone numbers: {', '.join(invalid_numbers)}"
            )
        
        # Send bulk messages
        result = whatsapp_service.send_bulk_messages(
            bulk_data.recipients,
            bulk_data.message
        )
        
        # Log successful sends to database
        for detail in result.get("details", []):
            if detail.get("success"):
                # Try to find customer by phone
                customer = db.query(models.Customer).filter(
                    models.Customer.phone == detail.get("to")
                ).first()
                
                if customer:
                    log = models.CampaignLog(
                        campaign_id=None,
                        customer_id=customer.id,
                        status="sent"
                    )
                    db.add(log)
        
        db.commit()
        
        return {
            "success": True,
            "total": result.get("total"),
            "sent": result.get("sent"),
            "failed": result.get("failed"),
            "details": result.get("details")
        }
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send-template")
async def send_whatsapp_template(
    template_data: TemplateMessageSend,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a WhatsApp template message (pre-approved by Meta)
    
    Args:
        to: Recipient phone number
        template_name: Name of approved template
        language: Template language code
        components: Template components (optional)
    """
    try:
        # Validate phone number
        if not whatsapp_service.validate_phone_number(template_data.to):
            raise HTTPException(status_code=400, detail="Invalid phone number format")
        
        # Send template message
        result = whatsapp_service.send_template_message(
            template_data.to,
            template_data.template_name,
            template_data.language,
            template_data.components
        )
        
        # Log to database
        if result.get("success"):
            # Try to find customer by phone
            customer = db.query(models.Customer).filter(
                models.Customer.phone == template_data.to
            ).first()
            
            if customer:
                log = models.CampaignLog(
                    campaign_id=None,
                    customer_id=customer.id,
                    status="sent"
                )
                db.add(log)
                db.commit()
        
        return {
            "success": result.get("success"),
            "message_id": result.get("message_id"),
            "to": result.get("to"),
            "status": result.get("status"),
            "note": result.get("note")
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send-media")
async def send_whatsapp_media(
    media_data: MediaMessageSend,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a WhatsApp media message (image, video, document)
    
    Args:
        to: Recipient phone number
        media_type: Type of media (image, video, document)
        media_url: URL of the media file
        caption: Optional caption for the media
    """
    try:
        # Validate phone number
        if not whatsapp_service.validate_phone_number(media_data.to):
            raise HTTPException(status_code=400, detail="Invalid phone number format")
        
        # Validate media type
        valid_types = ["image", "video", "document"]
        if media_data.media_type not in valid_types:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid media type. Must be one of: {', '.join(valid_types)}"
            )
        
        # Send media message
        result = whatsapp_service.send_media_message(
            media_data.to,
            media_data.media_type,
            media_data.media_url,
            media_data.caption
        )
        
        # Log to database
        if result.get("success"):
            # Try to find customer by phone
            customer = db.query(models.Customer).filter(
                models.Customer.phone == media_data.to
            ).first()
            
            if customer:
                log = models.CampaignLog(
                    campaign_id=None,
                    customer_id=customer.id,
                    status="sent"
                )
                db.add(log)
                db.commit()
        
        return {
            "success": result.get("success"),
            "message_id": result.get("message_id"),
            "to": result.get("to"),
            "status": result.get("status"),
            "note": result.get("note")
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/templates")
async def get_whatsapp_templates(
    current_user: models.User = Depends(get_current_user)
):
    """Get list of approved WhatsApp message templates"""
    try:
        templates = whatsapp_service.get_templates()
        return {
            "success": True,
            "templates": templates,
            "total": len(templates)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/message-status/{message_id}")
async def get_message_status(
    message_id: str,
    current_user: models.User = Depends(get_current_user)
):
    """Get delivery status of a sent WhatsApp message"""
    try:
        status = whatsapp_service.get_message_status(message_id)
        return {
            "success": True,
            **status
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def whatsapp_health():
    """Check WhatsApp Cloud API connection status"""
    is_configured = whatsapp_service.phone_id and whatsapp_service.token
    
    return {
        "service": "WhatsApp Cloud API",
        "status": "configured" if is_configured else "mock_mode",
        "message": "API ready" if is_configured else "Using mock mode - configure credentials to use real API"
    }
