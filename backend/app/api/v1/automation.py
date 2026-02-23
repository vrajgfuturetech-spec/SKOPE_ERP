from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, extract
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any
from app.db.database import get_db
from app.db import models
from app.api.dependencies import get_current_user
from pydantic import BaseModel

router = APIRouter()

# ============ SCHEMAS ============

class AutomationRule(BaseModel):
    name: str
    trigger_type: str 
    condition: dict
    action_type: str
    action_config: dict
    is_active: bool = True

class MarketingInsight(BaseModel):
    type: str # 'opportunity', 'risk', 'achievement'
    priority: str # 'high', 'medium', 'low'
    title: str
    description: str
    potential_revenue: Optional[float] = None
    action_label: str
    action_endpoint: str

# ============ ADVANCED MARKETING INTELLIGENCE ============

@router.get("/marketing/insights", response_model=List[MarketingInsight])
def get_marketing_insights(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """
    Generates AI-driven marketing insights and opportunities.
    """
    insights = []
    
    # store filter
    filter_kwargs = {}
    if current_user.role != models.UserRole.SUPER_ADMIN:
        filter_kwargs['store_id'] = current_user.store_id

    # Insight 1: Churn Risk Detection (High Value Customers)
    ninety_days_ago = datetime.now() - timedelta(days=90)
    churn_risk_customers = db.query(models.Customer).filter(
        models.Customer.total_purchases > 50000, # High value
        models.Customer.id.notin_(
            db.query(models.Sale.customer_id).filter(models.Sale.sale_date >= ninety_days_ago)
        ),
        **filter_kwargs
    ).all()
    
    if churn_risk_customers:
        potential_loss = sum(c.total_purchases for c in churn_risk_customers) * 0.2 # Estimated future value lost
        insights.append({
            "type": "risk",
            "priority": "high",
            "title": f"{len(churn_risk_customers)} VIP Customers at Risk",
            "description": "Several high-spending customers haven't purchased in 90+ days.",
            "potential_revenue": potential_loss,
            "action_label": "Launch Win-Back Campaign",
            "action_endpoint": "/winback"
        })

    # Insight 2: Upcoming Birthdays Opportunity
    today = datetime.now()
    next_week = today + timedelta(days=7)
    
    birthday_customers = db.query(models.Customer).filter(
        extract('month', models.Customer.date_of_birth) == today.month,
        extract('day', models.Customer.date_of_birth) >= today.day,
        extract('day', models.Customer.date_of_birth) <= next_week.day,
        **filter_kwargs
    ).count()
    
    if birthday_customers > 0:
        insights.append({
            "type": "opportunity",
            "priority": "medium",
            "title": f"{birthday_customers} Birthdays This Week",
            "description": "Perfect time to send personalized birthday offers to build loyalty.",
            "potential_revenue": birthday_customers * 2000, # Avg spend estimate
            "action_label": "Schedule Birthday Emails",
            "action_endpoint": "/birthdays"
        })

    # Insight 3: Dead Stock Monetization
    dead_stock = db.query(models.Product).filter(
        models.Product.current_stock > 20,
        models.Product.updated_at < ninety_days_ago, # Hasn't moved recently
        **filter_kwargs
    ).all()
    
    if dead_stock:
        value = sum(p.current_stock * p.unit_price for p in dead_stock)
        insights.append({
            "type": "opportunity",
            "priority": "medium",
            "title": "Clearance Opportunity",
            "description": f"You have ₹{value:,.0f} tied up in slow-moving inventory.",
            "potential_revenue": value * 0.7, # 30% discount
            "action_label": "Create Clearance Sale",
            "action_endpoint": "/clearance"
        })

    return insights

# ============ CAMPAIGN GENERATORS ============

@router.post("/winback")
def launch_winback_campaign(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Auto-generates and schedules a win-back campaign for at-risk VIPs"""
    try:
        # Get at-risk customers
        ninety_days_ago = datetime.now() - timedelta(days=90)
        
        filter_kwargs = {}
        if current_user.role != models.UserRole.SUPER_ADMIN:
            filter_kwargs['store_id'] = current_user.store_id
        
        churn_risk_customers = db.query(models.Customer).filter(
            models.Customer.total_purchases > 50000,
            models.Customer.id.notin_(
                db.query(models.Sale.customer_id).filter(models.Sale.sale_date >= ninety_days_ago)
            ),
            **filter_kwargs
        ).all()
        
        # Create campaign
        campaign = models.Campaign(
            name=f"VIP Win-Back - {datetime.now().strftime('%b %Y')}",
            description=f"Win-back campaign targeting {len(churn_risk_customers)} VIP customers who haven't purchased in 90+ days",
            campaign_type=models.CampaignType.EMAIL,
            trigger_type=models.CampaignTrigger.NO_PURCHASE_30_DAYS,
            status=models.CampaignStatus.ACTIVE,
            store_id=current_user.store_id,
            created_by=current_user.id,
            message_template="We miss you! As one of our valued VIP customers, we have a special offer just for you. Come back and enjoy exclusive discounts!",
            subject="We Miss You! Special VIP Offer Inside",
            start_date=datetime.now(),
            end_date=datetime.now() + timedelta(days=30)
        )
        db.add(campaign)
        db.commit()
        db.refresh(campaign)
        
        # Create campaign logs for each customer
        for customer in churn_risk_customers[:50]:  # Limit to 50 for demo
            log = models.CampaignLog(
                campaign_id=campaign.id,
                customer_id=customer.id,
                status="scheduled"
            )
            db.add(log)
        
        db.commit()
        
        return {
            "success": True,
            "message": "Win-back campaign created successfully",
            "campaign_id": campaign.id,
            "target_customers": len(churn_risk_customers)
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create campaign: {str(e)}")
    
@router.post("/birthdays")
def launch_birthday_campaign(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Auto-generates monthly birthday campaign"""
    try:
        # Get birthday customers
        today = datetime.now()
        next_week = today + timedelta(days=7)
        
        filter_kwargs = {}
        if current_user.role != models.UserRole.SUPER_ADMIN:
            filter_kwargs['store_id'] = current_user.store_id
        
        birthday_customers = db.query(models.Customer).filter(
            extract('month', models.Customer.date_of_birth) == today.month,
            extract('day', models.Customer.date_of_birth) >= today.day,
            extract('day', models.Customer.date_of_birth) <= next_week.day,
            **filter_kwargs
        ).all()
        
        # Create campaign
        campaign = models.Campaign(
            name=f"Birthday Special - {datetime.now().strftime('%B')}",
            description=f"Birthday campaign for {len(birthday_customers)} customers with birthdays this week",
            campaign_type=models.CampaignType.EMAIL,
            trigger_type=models.CampaignTrigger.BIRTHDAY,
            status=models.CampaignStatus.ACTIVE,
            store_id=current_user.store_id,
            created_by=current_user.id,
            message_template="Happy Birthday {{customer_name}}! 🎉 Celebrate your special day with a special gift from us. Visit our store to claim your birthday surprise!",
            subject="Happy Birthday {{customer_name}}! 🎂 Special Gift Waiting",
            start_date=datetime.now(),
            end_date=datetime.now() + timedelta(days=7)
        )
        db.add(campaign)
        db.commit()
        db.refresh(campaign)
        
        # Create campaign logs
        for customer in birthday_customers:
            log = models.CampaignLog(
                campaign_id=campaign.id,
                customer_id=customer.id,
                status="scheduled"
            )
            db.add(log)
        
        db.commit()
        
        return {
            "success": True,
            "message": "Birthday campaign activated successfully",
            "campaign_id": campaign.id,
            "target_customers": len(birthday_customers)
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create campaign: {str(e)}")

@router.post("/clearance")
def launch_clearance_campaign(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Auto-generates clearance sale campaign for slow-moving inventory"""
    try:
        # Get slow-moving products
        ninety_days_ago = datetime.now() - timedelta(days=90)
        
        filter_kwargs = {}
        if current_user.role != models.UserRole.SUPER_ADMIN:
            filter_kwargs['store_id'] = current_user.store_id
        
        dead_stock = db.query(models.Product).filter(
            models.Product.current_stock > 20,
            models.Product.updated_at < ninety_days_ago,
            models.Product.is_active == True,
            **filter_kwargs
        ).all()
        
        if not dead_stock:
            return {
                "success": False,
                "message": "No slow-moving inventory found"
            }
        
        total_value = sum(p.current_stock * p.unit_price for p in dead_stock)
        
        # Create campaign
        campaign = models.Campaign(
            name=f"Clearance Sale - {datetime.now().strftime('%b %Y')}",
            description=f"Clearance sale for {len(dead_stock)} slow-moving products worth ₹{total_value:,.0f}",
            campaign_type=models.CampaignType.EMAIL,
            trigger_type=models.CampaignTrigger.MANUAL,
            status=models.CampaignStatus.ACTIVE,
            store_id=current_user.store_id,
            created_by=current_user.id,
            message_template="🔥 HUGE CLEARANCE SALE! Up to 30% off on selected items. Limited stock available. Shop now before it's gone!",
            subject="🔥 Clearance Sale - Up to 30% OFF!",
            discount_percentage=30.0,
            start_date=datetime.now(),
            end_date=datetime.now() + timedelta(days=14)
        )
        db.add(campaign)
        db.commit()
        db.refresh(campaign)
        
        # Get all customers for this store
        customers = db.query(models.Customer).filter(**filter_kwargs).limit(100).all()
        
        # Create campaign logs
        for customer in customers:
            log = models.CampaignLog(
                campaign_id=campaign.id,
                customer_id=customer.id,
                status="scheduled"
            )
            db.add(log)
        
        db.commit()
        
        return {
            "success": True,
            "message": "Clearance campaign created successfully",
            "campaign_id": campaign.id,
            "products_count": len(dead_stock),
            "total_value": total_value,
            "target_customers": len(customers)
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create campaign: {str(e)}")

# ============ SMART ALERTS SYSTEM (ENHANCED) ============

@router.get("/alerts/smart")
def get_smart_alerts(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    """Real-time business health monitoring"""
    
    alerts = []
    store_filter = {}
    if current_user.role != models.UserRole.SUPER_ADMIN:
        store_filter['store_id'] = current_user.store_id
    
    # 1. Critical Inventory
    critical_stock = db.query(models.Product).filter(
        models.Product.current_stock <= models.Product.minimum_stock * 0.5,
        models.Product.is_active == True,
        **store_filter
    ).limit(5).all()
    
    for p in critical_stock:
        alerts.append({
            "severity": "critical",
            "title": f"Low Stock: {p.name}",
            "message": f"Only {p.current_stock} left. Reorder immediately.",
            "action": "restock"
        })
        
    # 2. Daily Sales Velocity
    today = datetime.now().date()
    today_sales = db.query(func.sum(models.Sale.total_amount)).filter(
        func.date(models.Sale.sale_date) == today,
        **store_filter
    ).scalar() or 0
    
    avg_sales = 50000 # Placeholder - in real app would be calculated from history
    
    if today_sales > avg_sales * 1.5:
        alerts.append({
            "severity": "success",
            "title": "High Sales Velocity!",
            "message": f"Sales are 50% higher than average today (₹{today_sales:,.0f}).",
            "action": "view_report"
        })
    elif today_sales < avg_sales * 0.2 and datetime.now().hour > 18:
        alerts.append({
            "severity": "warning",
            "title": "Low Daily Sales",
            "message": "Sales are significantly lower than usual. Check store operations.",
            "action": "view_report"
        })

    return {"alerts": alerts}


