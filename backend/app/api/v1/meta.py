"""
Meta (Facebook/Instagram) Ads API Routes
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.db import models
from app.services.meta_ads import meta_ads_service
from pydantic import BaseModel

router = APIRouter()

# Schemas
class CampaignCreate(BaseModel):
    name: str
    objective: str = "OUTCOME_TRAFFIC"
    daily_budget: Optional[float] = None
    lifetime_budget: Optional[float] = None

class CampaignStatusUpdate(BaseModel):
    status: str  # ACTIVE, PAUSED, DELETED

# Routes
@router.get("/campaigns/{account_id}")
async def get_meta_campaigns(
    account_id: str,
    current_user: models.User = Depends(get_current_user)
):
    """
    Get all Meta Ads campaigns for an ad account
    
    Args:
        account_id: Meta Ad Account ID (format: act_123456789 or 123456789)
    """
    try:
        campaigns = meta_ads_service.list_campaigns(account_id)
        return {
            "success": True,
            "account_id": account_id,
            "campaigns": campaigns,
            "total": len(campaigns)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/campaigns/{account_id}/{campaign_id}")
async def get_meta_campaign_details(
    account_id: str,
    campaign_id: str,
    current_user: models.User = Depends(get_current_user)
):
    """Get detailed information about a specific Meta Ads campaign"""
    try:
        campaign = meta_ads_service.get_campaign_details(campaign_id)
        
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

@router.post("/campaigns/{account_id}")
async def create_meta_campaign(
    account_id: str,
    campaign_data: CampaignCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new Meta Ads campaign"""
    try:
        # Create campaign via Meta Ads API
        result = meta_ads_service.create_campaign(
            account_id,
            campaign_data.dict()
        )
        
        if not result:
            raise HTTPException(status_code=400, detail="Failed to create campaign")
        
        # Store in local database
        budget = campaign_data.daily_budget or campaign_data.lifetime_budget or 0
        
        db_campaign = models.Campaign(
            name=campaign_data.name,
            campaign_type="meta_ads",
            platform="meta",
            budget=budget,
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

@router.patch("/campaigns/{account_id}/{campaign_id}/status")
async def update_meta_campaign_status(
    account_id: str,
    campaign_id: str,
    status_update: CampaignStatusUpdate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update Meta Ads campaign status"""
    try:
        # Update via Meta Ads API
        success = meta_ads_service.update_campaign_status(
            campaign_id,
            status_update.status
        )
        
        if not success:
            raise HTTPException(status_code=400, detail="Failed to update campaign status")
        
        # Update local database
        db_campaign = db.query(models.Campaign).filter(
            models.Campaign.external_campaign_id == campaign_id,
            models.Campaign.platform == "meta"
        ).first()
        
        if db_campaign:
            status_map = {
                "ACTIVE": "active",
                "PAUSED": "paused",
                "DELETED": "completed"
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

@router.get("/accounts")
async def get_meta_ad_accounts(
    current_user: models.User = Depends(get_current_user)
):
    """Get list of Meta Ad Accounts accessible with current token"""
    try:
        accounts = meta_ads_service.get_ad_accounts()
        return {
            "success": True,
            "accounts": accounts,
            "total": len(accounts)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def meta_ads_health():
    """Check Meta Ads API connection status"""
    is_configured = meta_ads_service.api is not None
    
    return {
        "service": "Meta Ads",
        "status": "configured" if is_configured else "mock_mode",
        "message": "API ready" if is_configured else "Using mock data - configure credentials to use real API"
    }
