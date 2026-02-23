import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.database import SessionLocal
from app.db import models

def seed_templates():
    db = SessionLocal()
    try:
        # Get the first store
        store = db.query(models.Store).first()
        if not store:
            print("No store found. Please create a store first.")
            return
        
        # Get admin user
        admin = db.query(models.User).filter(models.User.role == models.UserRole.SUPER_ADMIN).first()
        if not admin:
            print("No admin user found.")
            return
        
        # Check if templates already exist
        existing = db.query(models.MessageTemplate).first()
        if existing:
            print("Templates already exist. Skipping seed.")
            return
        
        templates = [
            {
                'store_id': store.id,
                'name': 'Welcome Email',
                'type': models.TemplateType.EMAIL,
                'subject': 'Welcome to {store_name}!',
                'content': '''Hi {customer_name},

Welcome to {store_name}! We're thrilled to have you as our customer.

As a special welcome gift, enjoy 10% OFF on your next purchase with code: WELCOME10

Visit us today and explore our amazing collection!

Best regards,
{store_name} Team''',
                'is_active': True,
                'created_by': admin.id
            },
            {
                'store_id': store.id,
                'name': 'Order Confirmation SMS',
                'type': models.TemplateType.SMS,
                'subject': None,
                'content': 'Your order #{order_id} has been confirmed! Track your order: {tracking_url}. Thank you for shopping with {store_name}!',
                'is_active': True,
                'created_by': admin.id
            },
            {
                'store_id': store.id,
                'name': 'Birthday Wishes WhatsApp',
                'type': models.TemplateType.WHATSAPP,
                'subject': None,
                'content': '''🎉 Happy Birthday {customer_name}! 🎂

{store_name} wishes you a wonderful day filled with joy!

As a birthday gift, enjoy {discount}% OFF on your next purchase.
Use code: {code}

Valid for 7 days. Visit us now! 🎁''',
                'is_active': True,
                'created_by': admin.id
            },
            {
                'store_id': store.id,
                'name': 'Cart Abandonment Email',
                'type': models.TemplateType.EMAIL,
                'subject': 'You left something behind at {store_name}',
                'content': '''Hi {customer_name},

We noticed you left some items in your cart. Don't miss out!

Complete your purchase now and get FREE SHIPPING on orders above ₹999.

Your cart is waiting: {cart_url}

Hurry, items are selling fast!

Best regards,
{store_name} Team''',
                'is_active': True,
                'created_by': admin.id
            },
            {
                'store_id': store.id,
                'name': 'Festival Offer SMS',
                'type': models.TemplateType.SMS,
                'subject': None,
                'content': '🪔 Festival Special! Get {discount}% OFF at {store_name}. Use code: {code}. Offer valid till {end_date}. Shop now!',
                'is_active': True,
                'created_by': admin.id
            },
            {
                'store_id': store.id,
                'name': 'Win-Back Campaign Email',
                'type': models.TemplateType.EMAIL,
                'subject': 'We Miss You at {store_name}!',
                'content': '''Hi {customer_name},

It's been a while since we last saw you at {store_name}.

We'd love to have you back! Here's an exclusive {discount}% OFF just for you.
Use code: {code}

This offer is valid for the next 7 days only.

Come back and discover what's new!

Best regards,
{store_name} Team''',
                'is_active': True,
                'created_by': admin.id
            }
        ]
        
        for template_data in templates:
            template = models.MessageTemplate(**template_data)
            db.add(template)
        
        db.commit()
        print(f"✅ Successfully seeded {len(templates)} templates!")
        
    except Exception as e:
        print(f"Error seeding templates: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_templates()
