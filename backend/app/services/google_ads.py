"""
Google Ads Integration Service
Uses official Google Ads API (free)
"""
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException
from typing import List, Dict, Optional
import os
from app.core.config import settings

class GoogleAdsService:
    """Service for interacting with Google Ads API"""
    
    def __init__(self):
        """Initialize Google Ads client"""
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Google Ads client with credentials"""
        try:
            # Google Ads API requires a YAML config or dict config
            credentials = {
                "developer_token": os.getenv("GOOGLE_DEVELOPER_TOKEN"),
                "client_id": os.getenv("GOOGLE_CLIENT_ID"),
                "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
                "refresh_token": os.getenv("GOOGLE_REFRESH_TOKEN"),
                "use_proto_plus": True
            }
            
            # Only initialize if credentials are available
            if all(credentials.values()):
                self.client = GoogleAdsClient.load_from_dict(credentials)
                print("[Google Ads] Client initialized successfully")
            else:
                print("[Google Ads] Credentials not configured - using mock mode")
                self.client = None
        except Exception as e:
            print(f"[Google Ads] Failed to initialize client: {e}")
            self.client = None
    
    def list_campaigns(self, customer_id: str) -> List[Dict]:
        """
        List all campaigns for a customer
        
        Args:
            customer_id: Google Ads customer ID (format: 123-456-7890)
        
        Returns:
            List of campaigns with id, name, status, budget
        """
        if not self.client:
            return self._get_mock_campaigns()
        
        try:
            # Remove dashes from customer ID
            customer_id = customer_id.replace("-", "")
            
            ga_service = self.client.get_service("GoogleAdsService")
            
            query = """
                SELECT
                    campaign.id,
                    campaign.name,
                    campaign.status,
                    campaign.advertising_channel_type,
                    campaign_budget.amount_micros,
                    metrics.impressions,
                    metrics.clicks,
                    metrics.cost_micros,
                    metrics.conversions
                FROM campaign
                WHERE campaign.status != 'REMOVED'
                ORDER BY campaign.name
            """
            
            response = ga_service.search(customer_id=customer_id, query=query)
            
            campaigns = []
            for row in response:
                campaign = row.campaign
                metrics = row.metrics
                budget = row.campaign_budget
                
                campaigns.append({
                    "id": campaign.id,
                    "name": campaign.name,
                    "status": campaign.status.name,
                    "channel_type": campaign.advertising_channel_type.name,
                    "budget": budget.amount_micros / 1_000_000 if budget.amount_micros else 0,
                    "impressions": metrics.impressions,
                    "clicks": metrics.clicks,
                    "cost": metrics.cost_micros / 1_000_000 if metrics.cost_micros else 0,
                    "conversions": metrics.conversions,
                    "platform": "google"
                })
            
            return campaigns
            
        except GoogleAdsException as ex:
            print(f"[Google Ads] Request failed: {ex}")
            return self._get_mock_campaigns()
        except Exception as e:
            print(f"[Google Ads] Error: {e}")
            return self._get_mock_campaigns()
    
    def get_campaign_details(self, customer_id: str, campaign_id: str) -> Optional[Dict]:
        """Get detailed information about a specific campaign"""
        if not self.client:
            campaigns = self._get_mock_campaigns()
            return next((c for c in campaigns if str(c["id"]) == str(campaign_id)), None)
        
        try:
            customer_id = customer_id.replace("-", "")
            ga_service = self.client.get_service("GoogleAdsService")
            
            query = f"""
                SELECT
                    campaign.id,
                    campaign.name,
                    campaign.status,
                    campaign.advertising_channel_type,
                    campaign.start_date,
                    campaign.end_date,
                    campaign_budget.amount_micros,
                    metrics.impressions,
                    metrics.clicks,
                    metrics.cost_micros,
                    metrics.conversions,
                    metrics.ctr,
                    metrics.average_cpc
                FROM campaign
                WHERE campaign.id = {campaign_id}
            """
            
            response = ga_service.search(customer_id=customer_id, query=query)
            
            for row in response:
                campaign = row.campaign
                metrics = row.metrics
                budget = row.campaign_budget
                
                return {
                    "id": campaign.id,
                    "name": campaign.name,
                    "status": campaign.status.name,
                    "channel_type": campaign.advertising_channel_type.name,
                    "start_date": campaign.start_date,
                    "end_date": campaign.end_date,
                    "budget": budget.amount_micros / 1_000_000 if budget.amount_micros else 0,
                    "impressions": metrics.impressions,
                    "clicks": metrics.clicks,
                    "cost": metrics.cost_micros / 1_000_000 if metrics.cost_micros else 0,
                    "conversions": metrics.conversions,
                    "ctr": metrics.ctr,
                    "avg_cpc": metrics.average_cpc / 1_000_000 if metrics.average_cpc else 0,
                    "platform": "google"
                }
            
            return None
            
        except Exception as e:
            print(f"[Google Ads] Error getting campaign details: {e}")
            return None
    
    def create_campaign(self, customer_id: str, campaign_data: Dict) -> Optional[Dict]:
        """
        Create a new Google Ads campaign
        
        Args:
            customer_id: Google Ads customer ID
            campaign_data: Campaign configuration
        
        Returns:
            Created campaign details or None
        """
        if not self.client:
            print("[Google Ads] Mock mode - campaign creation simulated")
            return {
                "id": "mock_campaign_123",
                "name": campaign_data.get("name"),
                "status": "PAUSED",
                "message": "Mock campaign created (Google Ads not configured)"
            }
        
        try:
            customer_id = customer_id.replace("-", "")
            
            campaign_service = self.client.get_service("CampaignService")
            campaign_budget_service = self.client.get_service("CampaignBudgetService")
            
            # Create budget first
            budget_operation = self.client.get_type("CampaignBudgetOperation")
            budget = budget_operation.create
            budget.name = f"Budget for {campaign_data.get('name')}"
            budget.amount_micros = int(campaign_data.get("budget", 1000) * 1_000_000)
            budget.delivery_method = self.client.enums.BudgetDeliveryMethodEnum.STANDARD
            
            budget_response = campaign_budget_service.mutate_campaign_budgets(
                customer_id=customer_id,
                operations=[budget_operation]
            )
            budget_resource_name = budget_response.results[0].resource_name
            
            # Create campaign
            campaign_operation = self.client.get_type("CampaignOperation")
            campaign = campaign_operation.create
            campaign.name = campaign_data.get("name")
            campaign.status = self.client.enums.CampaignStatusEnum.PAUSED
            campaign.advertising_channel_type = self.client.enums.AdvertisingChannelTypeEnum.SEARCH
            campaign.campaign_budget = budget_resource_name
            
            campaign_response = campaign_service.mutate_campaigns(
                customer_id=customer_id,
                operations=[campaign_operation]
            )
            
            return {
                "id": campaign_response.results[0].resource_name.split("/")[-1],
                "name": campaign_data.get("name"),
                "status": "PAUSED",
                "message": "Campaign created successfully"
            }
            
        except Exception as e:
            print(f"[Google Ads] Error creating campaign: {e}")
            return None
    
    def update_campaign_status(self, customer_id: str, campaign_id: str, status: str) -> bool:
        """Update campaign status (ENABLED, PAUSED, REMOVED)"""
        if not self.client:
            print(f"[Google Ads] Mock mode - status update simulated: {status}")
            return True
        
        try:
            customer_id = customer_id.replace("-", "")
            campaign_service = self.client.get_service("CampaignService")
            
            campaign_operation = self.client.get_type("CampaignOperation")
            campaign = campaign_operation.update
            campaign.resource_name = campaign_service.campaign_path(customer_id, campaign_id)
            
            # Map status string to enum
            status_enum = getattr(self.client.enums.CampaignStatusEnum, status.upper())
            campaign.status = status_enum
            
            campaign_service.mutate_campaigns(
                customer_id=customer_id,
                operations=[campaign_operation]
            )
            
            return True
            
        except Exception as e:
            print(f"[Google Ads] Error updating campaign status: {e}")
            return False
    
    def _get_mock_campaigns(self) -> List[Dict]:
        """Return mock campaigns for demo/testing"""
        return [
            {
                "id": "12345678901",
                "name": "Local Search - Electronics Store",
                "status": "ENABLED",
                "channel_type": "SEARCH",
                "budget": 2000.0,
                "impressions": 15420,
                "clicks": 342,
                "cost": 1850.50,
                "conversions": 28,
                "platform": "google"
            },
            {
                "id": "12345678902",
                "name": "Display Remarketing - Past Visitors",
                "status": "ENABLED",
                "channel_type": "DISPLAY",
                "budget": 1500.0,
                "impressions": 45230,
                "clicks": 892,
                "cost": 1245.75,
                "conversions": 15,
                "platform": "google"
            },
            {
                "id": "12345678903",
                "name": "YouTube - Brand Awareness",
                "status": "PAUSED",
                "channel_type": "VIDEO",
                "budget": 3000.0,
                "impressions": 125000,
                "clicks": 1250,
                "cost": 2450.00,
                "conversions": 8,
                "platform": "google"
            }
        ]

# Singleton instance
google_ads_service = GoogleAdsService()
