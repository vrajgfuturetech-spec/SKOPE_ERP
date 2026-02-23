"""
Google Ads API Routes
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.db import models
from app.services.google_ads import google_ads_service
from pydantic import BaseModel

router = APIRouter()

# Schemas
class CampaignCreate(BaseModel):
    name: str
    budget: float
    objective: Optional[str] = "SEARCH"

class CampaignStatusUpdate(BaseModel):
    status: str  # ENABLED, PAUSED, REMOVED

# Routes
@router.get("/campaigns/{customer_id}")
async def get_google_campaigns(
    customer_id: str,
    current_user: models.User = Depends(get_current_user)
):
    """
    Get all Google Ads campaigns for a customer
    
    Args:
        customer_id: Google Ads customer ID (format: 123-456-7890)
    """
    try:
        campaigns = google_ads_service.list_campaigns(customer_id)
        return {
            "success": True,
            "customer_id": customer_id,
            "campaigns": campaigns,
            "total": len(campaigns)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/campaigns/{customer_id}/{campaign_id}")
async def get_google_campaign_details(
    customer_id: str,
    campaign_id: str,
    current_user: models.User = Depends(get_current_user)
):
    """Get detailed information about a specific Google Ads campaign"""
    try:
        campaign = google_ads_service.get_campaign_details(customer_id, campaign_id)
        
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        
        return {
            "success": True,
            "campaign": campaign
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/campaigns/{customer_id}")
async def create_google_campaign(
    customer_id: str,
    campaign_data: CampaignCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new Google Ads campaign"""
    try:
        # Create campaign via Google Ads API
        result = google_ads_service.create_campaign(
            customer_id,
            campaign_data.dict()
        )
        
        if not result:
            raise HTTPException(status_code=400, detail="Failed to create campaign")
        
        # Store in local database
        db_campaign = models.Campaign(
            name=campaign_data.name,
            campaign_type="google_ads",
            platform="google",
            budget=campaign_data.budget,
            status="active",
            store_id=current_user.store_id,
            created_by=current_user.id,
            external_campaign_id=result.get("id")
        )
        
        db.add(db_campaign)
        db.commit()
        db.refresh(db_campaign)
        
        return {
            "success": True,
            "message": "Campaign created successfully",
            "campaign": result,
            "local_id": db_campaign.id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.patch("/campaigns/{customer_id}/{campaign_id}/status")
async def update_google_campaign_status(
    customer_id: str,
    campaign_id: str,
    status_update: CampaignStatusUpdate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update Google Ads campaign status"""
    try:
        # Update via Google Ads API
        success = google_ads_service.update_campaign_status(
            customer_id,
            campaign_id,
            status_update.status
        )
        
        if not success:
            raise HTTPException(status_code=400, detail="Failed to update campaign status")
        
        # Update local database
        db_campaign = db.query(models.Campaign).filter(
            models.Campaign.external_campaign_id == campaign_id,
            models.Campaign.platform == "google"
        ).first()
        
        if db_campaign:
            status_map = {
                "ENABLED": "active",
                "PAUSED": "paused",
                "REMOVED": "completed"
            }
            db_campaign.status = status_map.get(status_update.status.upper(), "paused")
            db.commit()
        
        return {
            "success": True,
            "message": "Campaign status updated successfully"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def google_ads_health():
    """Check Google Ads API connection status"""
    is_configured = google_ads_service.client is not None
    
    return {
        "service": "Google Ads",
        "status": "configured" if is_configured else "mock_mode",
        "message": "API ready" if is_configured else "Using mock data - configure credentials to use real API"
    }
