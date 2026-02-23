"""
Meta (Facebook/Instagram) Ads Integration Service
Uses official Facebook Business SDK (free)
"""
from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.campaign import Campaign as FBCampaign
from facebook_business.adobjects.adset import AdSet
from facebook_business.adobjects.ad import Ad
from facebook_business.exceptions import FacebookRequestError
from typing import List, Dict, Optional
import os

class MetaAdsService:
    """Service for interacting with Meta (Facebook/Instagram) Ads API"""
    
    def __init__(self):
        """Initialize Meta Ads API"""
        self.api = None
        self._initialize_api()
    
    def _initialize_api(self):
        """Initialize Facebook Ads API with access token"""
        try:
            access_token = os.getenv("META_ACCESS_TOKEN")
            app_id = os.getenv("META_APP_ID")
            app_secret = os.getenv("META_APP_SECRET")
            
            if access_token:
                FacebookAdsApi.init(
                    app_id=app_id,
                    app_secret=app_secret,
                    access_token=access_token
                )
                self.api = FacebookAdsApi.get_default_api()
                print("[Meta Ads] API initialized successfully")
            else:
                print("[Meta Ads] Access token not configured - using mock mode")
                self.api = None
        except Exception as e:
            print(f"[Meta Ads] Failed to initialize API: {e}")
            self.api = None
    
    def list_campaigns(self, account_id: str) -> List[Dict]:
        """
        List all campaigns for an ad account
        
        Args:
            account_id: Meta Ad Account ID (format: act_123456789)
        
        Returns:
            List of campaigns with id, name, status, budget
        """
        if not self.api:
            return self._get_mock_campaigns()
        
        try:
            # Ensure account_id has 'act_' prefix
            if not account_id.startswith("act_"):
                account_id = f"act_{account_id}"
            
            account = AdAccount(account_id)
            
            # Fetch campaigns with insights
            campaigns = account.get_campaigns(
                fields=[
                    FBCampaign.Field.id,
                    FBCampaign.Field.name,
                    FBCampaign.Field.status,
                    FBCampaign.Field.objective,
                    FBCampaign.Field.daily_budget,
                    FBCampaign.Field.lifetime_budget,
                    FBCampaign.Field.created_time,
                    FBCampaign.Field.start_time,
                    FBCampaign.Field.stop_time,
                ]
            )
            
            result = []
            for campaign in campaigns:
                # Get campaign insights
                insights = self._get_campaign_insights(campaign.get_id())
                
                result.append({
                    "id": campaign.get_id(),
                    "name": campaign.get(FBCampaign.Field.name),
                    "status": campaign.get(FBCampaign.Field.status),
                    "objective": campaign.get(FBCampaign.Field.objective),
                    "daily_budget": float(campaign.get(FBCampaign.Field.daily_budget, 0)) / 100 if campaign.get(FBCampaign.Field.daily_budget) else 0,
                    "lifetime_budget": float(campaign.get(FBCampaign.Field.lifetime_budget, 0)) / 100 if campaign.get(FBCampaign.Field.lifetime_budget) else 0,
                    "created_time": campaign.get(FBCampaign.Field.created_time),
                    "start_time": campaign.get(FBCampaign.Field.start_time),
                    "stop_time": campaign.get(FBCampaign.Field.stop_time),
                    "impressions": insights.get("impressions", 0),
                    "clicks": insights.get("clicks", 0),
                    "spend": insights.get("spend", 0),
                    "conversions": insights.get("conversions", 0),
                    "platform": "meta"
                })
            
            return result
            
        except FacebookRequestError as e:
            print(f"[Meta Ads] API request failed: {e}")
            return self._get_mock_campaigns()
        except Exception as e:
            print(f"[Meta Ads] Error: {e}")
            return self._get_mock_campaigns()
    
    def _get_campaign_insights(self, campaign_id: str) -> Dict:
        """Get insights (metrics) for a campaign"""
        if not self.api:
            return {}
        
        try:
            campaign = FBCampaign(campaign_id)
            insights = campaign.get_insights(
                fields=[
                    'impressions',
                    'clicks',
                    'spend',
                    'actions',
                    'ctr',
                    'cpc',
                    'cpp'
                ],
                params={
                    'time_range': {'since': '2024-01-01', 'until': '2024-12-31'}
                }
            )
            
            if insights:
                insight = insights[0]
                
                # Extract conversions from actions
                conversions = 0
                actions = insight.get('actions', [])
                for action in actions:
                    if action.get('action_type') in ['purchase', 'lead', 'complete_registration']:
                        conversions += int(action.get('value', 0))
                
                return {
                    "impressions": int(insight.get('impressions', 0)),
                    "clicks": int(insight.get('clicks', 0)),
                    "spend": float(insight.get('spend', 0)),
                    "conversions": conversions,
                    "ctr": float(insight.get('ctr', 0)),
                    "cpc": float(insight.get('cpc', 0))
                }
            
            return {}
            
        except Exception as e:
            print(f"[Meta Ads] Error getting insights: {e}")
            return {}
    
    def get_campaign_details(self, campaign_id: str) -> Optional[Dict]:
        """Get detailed information about a specific campaign"""
        if not self.api:
            campaigns = self._get_mock_campaigns()
            return next((c for c in campaigns if c["id"] == campaign_id), None)
        
        try:
            campaign = FBCampaign(campaign_id)
            campaign_data = campaign.api_get(
                fields=[
                    FBCampaign.Field.id,
                    FBCampaign.Field.name,
                    FBCampaign.Field.status,
                    FBCampaign.Field.objective,
                    FBCampaign.Field.daily_budget,
                    FBCampaign.Field.lifetime_budget,
                    FBCampaign.Field.created_time,
                    FBCampaign.Field.start_time,
                    FBCampaign.Field.stop_time,
                ]
            )
            
            insights = self._get_campaign_insights(campaign_id)
            
            return {
                "id": campaign_data.get_id(),
                "name": campaign_data.get(FBCampaign.Field.name),
                "status": campaign_data.get(FBCampaign.Field.status),
                "objective": campaign_data.get(FBCampaign.Field.objective),
                "daily_budget": float(campaign_data.get(FBCampaign.Field.daily_budget, 0)) / 100 if campaign_data.get(FBCampaign.Field.daily_budget) else 0,
                "lifetime_budget": float(campaign_data.get(FBCampaign.Field.lifetime_budget, 0)) / 100 if campaign_data.get(FBCampaign.Field.lifetime_budget) else 0,
                "created_time": campaign_data.get(FBCampaign.Field.created_time),
                "start_time": campaign_data.get(FBCampaign.Field.start_time),
                "stop_time": campaign_data.get(FBCampaign.Field.stop_time),
                **insights,
                "platform": "meta"
            }
            
        except Exception as e:
            print(f"[Meta Ads] Error getting campaign details: {e}")
            return None
    
    def create_campaign(self, account_id: str, campaign_data: Dict) -> Optional[Dict]:
        """
        Create a new Meta Ads campaign
        
        Args:
            account_id: Meta Ad Account ID
            campaign_data: Campaign configuration
        
        Returns:
            Created campaign details or None
        """
        if not self.api:
            print("[Meta Ads] Mock mode - campaign creation simulated")
            return {
                "id": "mock_campaign_456",
                "name": campaign_data.get("name"),
                "status": "PAUSED",
                "message": "Mock campaign created (Meta Ads not configured)"
            }
        
        try:
            if not account_id.startswith("act_"):
                account_id = f"act_{account_id}"
            
            account = AdAccount(account_id)
            
            params = {
                FBCampaign.Field.name: campaign_data.get("name"),
                FBCampaign.Field.objective: campaign_data.get("objective", "OUTCOME_TRAFFIC"),
                FBCampaign.Field.status: FBCampaign.Status.paused,
                FBCampaign.Field.special_ad_categories: []
            }
            
            # Add budget
            if campaign_data.get("daily_budget"):
                params[FBCampaign.Field.daily_budget] = int(campaign_data.get("daily_budget") * 100)
            elif campaign_data.get("lifetime_budget"):
                params[FBCampaign.Field.lifetime_budget] = int(campaign_data.get("lifetime_budget") * 100)
            
            campaign = account.create_campaign(params=params)
            
            return {
                "id": campaign.get_id(),
                "name": campaign_data.get("name"),
                "status": "PAUSED",
                "message": "Campaign created successfully"
            }
            
        except Exception as e:
            print(f"[Meta Ads] Error creating campaign: {e}")
            return None
    
    def update_campaign_status(self, campaign_id: str, status: str) -> bool:
        """Update campaign status (ACTIVE, PAUSED, DELETED)"""
        if not self.api:
            print(f"[Meta Ads] Mock mode - status update simulated: {status}")
            return True
        
        try:
            campaign = FBCampaign(campaign_id)
            
            # Map status string to Meta status
            status_map = {
                "ACTIVE": FBCampaign.Status.active,
                "PAUSED": FBCampaign.Status.paused,
                "DELETED": FBCampaign.Status.deleted
            }
            
            campaign.api_update(
                params={
                    FBCampaign.Field.status: status_map.get(status.upper(), FBCampaign.Status.paused)
                }
            )
            
            return True
            
        except Exception as e:
            print(f"[Meta Ads] Error updating campaign status: {e}")
            return False
    
    def get_ad_accounts(self) -> List[Dict]:
        """Get list of ad accounts accessible with current token"""
        if not self.api:
            return [
                {
                    "id": "act_123456789",
                    "name": "Demo Ad Account",
                    "currency": "INR",
                    "timezone_name": "Asia/Kolkata"
                }
            ]
        
        try:
            from facebook_business.adobjects.user import User
            
            me = User(fbid='me')
            accounts = me.get_ad_accounts(
                fields=[
                    'id',
                    'name',
                    'currency',
                    'timezone_name',
                    'account_status'
                ]
            )
            
            return [
                {
                    "id": account.get('id'),
                    "name": account.get('name'),
                    "currency": account.get('currency'),
                    "timezone_name": account.get('timezone_name'),
                    "status": account.get('account_status')
                }
                for account in accounts
            ]
            
        except Exception as e:
            print(f"[Meta Ads] Error getting ad accounts: {e}")
            return []
    
    def _get_mock_campaigns(self) -> List[Dict]:
        """Return mock campaigns for demo/testing"""
        return [
            {
                "id": "23847656789012345",
                "name": "Summer Sale - Facebook Feed",
                "status": "ACTIVE",
                "objective": "OUTCOME_SALES",
                "daily_budget": 1500.0,
                "lifetime_budget": 0,
                "impressions": 45230,
                "clicks": 1245,
                "spend": 12450.50,
                "conversions": 89,
                "platform": "meta"
            },
            {
                "id": "23847656789012346",
                "name": "Instagram Stories - New Collection",
                "status": "ACTIVE",
                "objective": "OUTCOME_AWARENESS",
                "daily_budget": 1000.0,
                "lifetime_budget": 0,
                "impressions": 78450,
                "clicks": 892,
                "spend": 8920.00,
                "conversions": 34,
                "platform": "meta"
            },
            {
                "id": "23847656789012347",
                "name": "WhatsApp Click to Chat",
                "status": "PAUSED",
                "objective": "OUTCOME_ENGAGEMENT",
                "daily_budget": 800.0,
                "lifetime_budget": 0,
                "impressions": 23450,
                "clicks": 456,
                "spend": 4560.00,
                "conversions": 67,
                "platform": "meta"
            }
        ]

# Singleton instance
meta_ads_service = MetaAdsService()
