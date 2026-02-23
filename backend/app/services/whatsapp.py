"""
WhatsApp Cloud API Integration Service
Uses official WhatsApp Business Cloud API (free tier available)
"""
import requests
from typing import Dict, Optional, List
import os
import json

class WhatsAppService:
    """Service for sending messages via WhatsApp Cloud API"""
    
    def __init__(self):
        """Initialize WhatsApp Cloud API"""
        self.phone_id = os.getenv("WA_PHONE_ID")
        self.token = os.getenv("WA_TOKEN")
        self.api_version = "v19.0"
        self.base_url = f"https://graph.facebook.com/{self.api_version}"
        
        if self.phone_id and self.token:
            print("[WhatsApp] Service initialized successfully")
        else:
            print("[WhatsApp] Credentials not configured - using mock mode")
    
    def send_message(self, to: str, message: str) -> Dict:
        """
        Send a text message via WhatsApp
        
        Args:
            to: Recipient phone number (with country code, e.g., 919876543210)
            message: Message text to send
        
        Returns:
            Response dict with success status and message ID
        """
        if not self.phone_id or not self.token:
            print(f"[WhatsApp] Mock mode - message to {to}: {message}")
            return {
                "success": True,
                "message_id": "mock_msg_123",
                "to": to,
                "status": "sent",
                "note": "Mock mode - WhatsApp not configured"
            }
        
        try:
            url = f"{self.base_url}/{self.phone_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messaging_product": "whatsapp",
                "recipient_type": "individual",
                "to": to,
                "type": "text",
                "text": {
                    "preview_url": False,
                    "body": message
                }
            }
            
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                "success": True,
                "message_id": data.get("messages", [{}])[0].get("id"),
                "to": to,
                "status": "sent"
            }
            
        except requests.exceptions.RequestException as e:
            print(f"[WhatsApp] Error sending message: {e}")
            return {
                "success": False,
                "error": str(e),
                "to": to,
                "status": "failed"
            }
    
    def send_template_message(self, to: str, template_name: str, language: str = "en", 
                            components: Optional[List[Dict]] = None) -> Dict:
        """
        Send a template message (pre-approved by Meta)
        
        Args:
            to: Recipient phone number
            template_name: Name of approved template
            language: Template language code
            components: Template components (header, body, buttons)
        
        Returns:
            Response dict with success status
        """
        if not self.phone_id or not self.token:
            print(f"[WhatsApp] Mock mode - template {template_name} to {to}")
            return {
                "success": True,
                "message_id": "mock_template_123",
                "to": to,
                "status": "sent",
                "note": "Mock mode - WhatsApp not configured"
            }
        
        try:
            url = f"{self.base_url}/{self.phone_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messaging_product": "whatsapp",
                "to": to,
                "type": "template",
                "template": {
                    "name": template_name,
                    "language": {
                        "code": language
                    }
                }
            }
            
            if components:
                payload["template"]["components"] = components
            
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                "success": True,
                "message_id": data.get("messages", [{}])[0].get("id"),
                "to": to,
                "status": "sent"
            }
            
        except requests.exceptions.RequestException as e:
            print(f"[WhatsApp] Error sending template: {e}")
            return {
                "success": False,
                "error": str(e),
                "to": to,
                "status": "failed"
            }
    
    def send_media_message(self, to: str, media_type: str, media_url: str, 
                          caption: Optional[str] = None) -> Dict:
        """
        Send a media message (image, video, document)
        
        Args:
            to: Recipient phone number
            media_type: Type of media (image, video, document)
            media_url: URL of the media file
            caption: Optional caption for the media
        
        Returns:
            Response dict with success status
        """
        if not self.phone_id or not self.token:
            print(f"[WhatsApp] Mock mode - {media_type} to {to}")
            return {
                "success": True,
                "message_id": "mock_media_123",
                "to": to,
                "status": "sent",
                "note": "Mock mode - WhatsApp not configured"
            }
        
        try:
            url = f"{self.base_url}/{self.phone_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json"
            }
            
            media_object = {
                "link": media_url
            }
            
            if caption and media_type in ["image", "video"]:
                media_object["caption"] = caption
            
            payload = {
                "messaging_product": "whatsapp",
                "to": to,
                "type": media_type,
                media_type: media_object
            }
            
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                "success": True,
                "message_id": data.get("messages", [{}])[0].get("id"),
                "to": to,
                "status": "sent"
            }
            
        except requests.exceptions.RequestException as e:
            print(f"[WhatsApp] Error sending media: {e}")
            return {
                "success": False,
                "error": str(e),
                "to": to,
                "status": "failed"
            }
    
    def send_bulk_messages(self, recipients: List[str], message: str) -> Dict:
        """
        Send the same message to multiple recipients
        
        Args:
            recipients: List of phone numbers
            message: Message text to send
        
        Returns:
            Summary of sent messages
        """
        results = {
            "total": len(recipients),
            "sent": 0,
            "failed": 0,
            "details": []
        }
        
        for recipient in recipients:
            result = self.send_message(recipient, message)
            
            if result.get("success"):
                results["sent"] += 1
            else:
                results["failed"] += 1
            
            results["details"].append({
                "to": recipient,
                "success": result.get("success"),
                "message_id": result.get("message_id"),
                "error": result.get("error")
            })
        
        return results
    
    def get_message_status(self, message_id: str) -> Dict:
        """
        Get delivery status of a sent message
        
        Args:
            message_id: WhatsApp message ID
        
        Returns:
            Message status information
        """
        if not self.phone_id or not self.token:
            return {
                "message_id": message_id,
                "status": "delivered",
                "note": "Mock mode - WhatsApp not configured"
            }
        
        # Note: WhatsApp Cloud API uses webhooks for status updates
        # This is a placeholder for webhook-based status tracking
        return {
            "message_id": message_id,
            "status": "unknown",
            "note": "Status tracking requires webhook configuration"
        }
    
    def get_templates(self) -> List[Dict]:
        """
        Get list of approved message templates
        
        Returns:
            List of template information
        """
        if not self.token:
            return [
                {
                    "name": "welcome_message",
                    "language": "en",
                    "status": "APPROVED",
                    "category": "MARKETING"
                },
                {
                    "name": "order_confirmation",
                    "language": "en",
                    "status": "APPROVED",
                    "category": "TRANSACTIONAL"
                }
            ]
        
        try:
            # Get WhatsApp Business Account ID from environment
            waba_id = os.getenv("WA_BUSINESS_ACCOUNT_ID")
            
            if not waba_id:
                return []
            
            url = f"{self.base_url}/{waba_id}/message_templates"
            
            headers = {
                "Authorization": f"Bearer {self.token}"
            }
            
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            data = response.json()
            
            templates = []
            for template in data.get("data", []):
                templates.append({
                    "name": template.get("name"),
                    "language": template.get("language"),
                    "status": template.get("status"),
                    "category": template.get("category"),
                    "components": template.get("components", [])
                })
            
            return templates
            
        except Exception as e:
            print(f"[WhatsApp] Error getting templates: {e}")
            return []
    
    def validate_phone_number(self, phone: str) -> bool:
        """
        Validate if a phone number is registered on WhatsApp
        
        Args:
            phone: Phone number to validate
        
        Returns:
            True if valid, False otherwise
        """
        # Basic validation - check format
        if not phone or len(phone) < 10:
            return False
        
        # Remove any non-digit characters
        phone_digits = ''.join(filter(str.isdigit, phone))
        
        # Should have country code + number (minimum 10 digits)
        return len(phone_digits) >= 10

# Singleton instance
whatsapp_service = WhatsAppService()
