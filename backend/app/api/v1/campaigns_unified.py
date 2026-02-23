"""
Unified Campaigns API - Combines Google, Meta, and WhatsApp campaigns
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.db import models
from app.services.google_ads import google_ads_service
from app.services.meta_ads import meta_ads_service
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

# Schemas
class CampaignFilter(BaseModel):
    platform: Optional[str] = None  # google, meta, whatsapp
    status: Optional[str] = None
    store_id: Optional[int] = None

# Routes
@router.get("/all")
async def get_all_campaigns(
    platform: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all campaigns from all platforms (Google, Meta, WhatsApp)
    Combined view of external and internal campaigns
    """
    try:
        all_campaigns = []
        
        # Get campaigns from local database
        query = db.query(models.Campaign).filter(
            models.Campaign.store_id == current_user.store_id
        )
        
        if platform:
            query = query.filter(models.Campaign.platform == platform)
        if status:
            query = query.filter(models.Campaign.status == status)
        
        local_campaigns = query.all()
        
        # Convert to dict
        for campaign in local_campaigns:
            all_campaigns.append({
                "id": campaign.id,
                "name": campaign.name,
                "platform": campaign.platform,
                "type": campaign.campaign_type,
                "status": campaign.status,
                "budget": campaign.budget,
                "created_at": campaign.created_at.isoformat() if campaign.created_at else None,
                "external_id": campaign.external_campaign_id,
                "source": "local"
            })
        
        return {
            "success": True,
            "campaigns": all_campaigns,
            "total": len(all_campaigns),
            "by_platform": {
                "google": len([c for c in all_campaigns if c["platform"] == "google"]),
                "meta": len([c for c in all_campaigns if c["platform"] == "meta"]),
                "whatsapp": len([c for c in all_campaigns if c["platform"] == "whatsapp"])
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/external")
async def get_external_campaigns(
    google_customer_id: Optional[str] = Query(None),
    meta_account_id: Optional[str] = Query(None),
    current_user: models.User = Depends(get_current_user)
):
    """
    Fetch campaigns directly from external platforms (Google & Meta)
    Real-time data from ad platforms
    """
    try:
        external_campaigns = {
            "google": [],
            "meta": []
        }
        
        # Fetch Google Ads campaigns
        if google_customer_id:
            try:
                google_campaigns = google_ads_service.list_campaigns(google_customer_id)
                external_campaigns["google"] = google_campaigns
            except Exception as e:
                print(f"Error fetching Google campaigns: {e}")
        
        # Fetch Meta Ads campaigns
        if meta_account_id:
            try:
                meta_campaigns = meta_ads_service.list_campaigns(meta_account_id)
                external_campaigns["meta"] = meta_campaigns
            except Exception as e:
                print(f"Error fetching Meta campaigns: {e}")
        
        total = len(external_campaigns["google"]) + len(external_campaigns["meta"])
        
        return {
            "success": True,
            "campaigns": external_campaigns,
            "total": total,
            "google_count": len(external_campaigns["google"]),
            "meta_count": len(external_campaigns["meta"])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/stats")
async def get_campaign_stats(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get aggregated campaign statistics"""
    try:
        # Get campaigns from database
        campaigns = db.query(models.Campaign).filter(
            models.Campaign.store_id == current_user.store_id
        ).all()
        
        # Calculate stats
        total_campaigns = len(campaigns)
        active_campaigns = len([c for c in campaigns if c.status == "active"])
        total_budget = sum(c.budget or 0 for c in campaigns)
        
        # Get campaign logs for sent messages
        logs = db.query(models.CampaignLog).join(
            models.Campaign
        ).filter(
            models.Campaign.store_id == current_user.store_id
        ).all()
        
        total_sent = len(logs)
        total_opened = len([l for l in logs if l.opened_at])
        total_clicked = len([l for l in logs if l.clicked_at])
        
        return {
            "success": True,
            "stats": {
                "total_campaigns": total_campaigns,
                "active_campaigns": active_campaigns,
                "paused_campaigns": len([c for c in campaigns if c.status == "paused"]),
                "completed_campaigns": len([c for c in campaigns if c.status == "completed"]),
                "total_budget": total_budget,
                "total_messages_sent": total_sent,
                "total_opened": total_opened,
                "total_clicked": total_clicked,
                "open_rate": (total_opened / total_sent * 100) if total_sent > 0 else 0,
                "click_rate": (total_clicked / total_sent * 100) if total_sent > 0 else 0,
                "by_platform": {
                    "google": len([c for c in campaigns if c.platform == "google"]),
                    "meta": len([c for c in campaigns if c.platform == "meta"]),
                    "whatsapp": len([c for c in campaigns if c.platform == "whatsapp"]),
                    "email": len([c for c in campaigns if c.campaign_type == "email"]),
                    "sms": len([c for c in campaigns if c.campaign_type == "sms"])
                }
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{campaign_id}")
async def get_campaign_details(
    campaign_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get detailed information about a specific campaign"""
    try:
        campaign = db.query(models.Campaign).filter(
            models.Campaign.id == campaign_id,
            models.Campaign.store_id == current_user.store_id
        ).first()
        
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        
        # Get campaign logs
        logs = db.query(models.CampaignLog).filter(
            models.CampaignLog.campaign_id == campaign_id
        ).all()
        
        return {
            "success": True,
            "campaign": {
                "id": campaign.id,
                "name": campaign.name,
                "platform": campaign.platform,
                "type": campaign.campaign_type,
                "status": campaign.status,
                "budget": campaign.budget,
                "created_at": campaign.created_at.isoformat() if campaign.created_at else None,
                "external_id": campaign.external_campaign_id,
                "total_sent": len(logs),
                "total_opened": len([l for l in logs if l.opened_at]),
                "total_clicked": len([l for l in logs if l.clicked_at]),
                "total_converted": len([l for l in logs if l.converted_at])
            },
            "logs": [
                {
                    "id": log.id,
                    "customer_phone": log.customer_phone,
                    "status": log.status,
                    "sent_at": log.sent_at.isoformat() if log.sent_at else None,
                    "opened_at": log.opened_at.isoformat() if log.opened_at else None,
                    "clicked_at": log.clicked_at.isoformat() if log.clicked_at else None
                }
                for log in logs[:100]  # Limit to 100 recent logs
            ]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{campaign_id}")
async def delete_campaign(
    campaign_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a campaign from local database"""
    try:
        campaign = db.query(models.Campaign).filter(
            models.Campaign.id == campaign_id,
            models.Campaign.store_id == current_user.store_id
        ).first()
        
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        
        db.delete(campaign)
        db.commit()
        
        return {
            "success": True,
            "message": "Campaign deleted successfully"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health/all")
async def check_all_services():
    """Check health status of all marketing services"""
    google_configured = google_ads_service.client is not None
    meta_configured = meta_ads_service.api is not None
    whatsapp_configured = bool(os.getenv("WA_PHONE_ID") and os.getenv("WA_TOKEN"))
    
    return {
        "success": True,
        "services": {
            "google_ads": {
                "status": "configured" if google_configured else "mock_mode",
                "ready": google_configured
            },
            "meta_ads": {
                "status": "configured" if meta_configured else "mock_mode",
                "ready": meta_configured
            },
            "whatsapp": {
                "status": "configured" if whatsapp_configured else "mock_mode",
                "ready": whatsapp_configured
            }
        },
        "overall_status": "ready" if (google_configured or meta_configured or whatsapp_configured) else "mock_mode"
    }

import os
