# 📱 Complete Marketing & Ads Integration Guide

## 🎯 Overview

Your SKOPE ERP now has a **fully functional Marketing Module** with Google Ads and Meta (Facebook/Instagram) integration. You can manage campaigns directly from your dashboard without leaving the application!

## 🆓 FREE Demo Mode (Sandbox)

Perfect for testing without spending money on real ads!

### How to Enable Demo Mode

1. **Navigate to Ad Integrations**
   - Click "Ad Integrations" in the sidebar
   - Or go to Marketing → Integrations tab

2. **Connect Sandbox Account**
   - Click "Try Demo Mode (Free)" button for Meta or Google
   - System automatically generates:
     - Mock ad account connection
     - 3-4 realistic demo campaigns
     - 30 days of performance data
     - Analytics and insights

3. **What You Get in Demo Mode**
   - ✅ Full campaign management interface
   - ✅ Realistic performance metrics
   - ✅ Campaign creation and editing
   - ✅ Analytics dashboards
   - ✅ Audience management
   - ✅ Creative asset uploads
   - ✅ No real money spent!

### Demo Mode Features

**Mock Campaigns Generated:**
- Summer Sale Extravaganza (ROAS: 4.5x)
- New Collection Launch (ROAS: 2.1x)
- Retargeting - Cart Abandoners (ROAS: 6.8x)
- Brand Awareness Video (ROAS: 1.5x)

**Realistic Data:**
- Daily impressions: 1,000-5,000
- Click-through rates: 1-3%
- Cost per click: ₹5-15
- Revenue attribution
- ROAS calculations

---

## 🔗 Real Account Integration

### Meta (Facebook/Instagram/WhatsApp) Setup

#### Prerequisites
1. **Meta Business Account**
   - Go to [business.facebook.com](https://business.facebook.com)
   - Create a Business Manager account
   - Add your Facebook Page
   - Create an Ad Account

2. **Get App Credentials**
   - Go to [developers.facebook.com](https://developers.facebook.com)
   - Create a new app (Business type)
   - Add "Marketing API" product
   - Get App ID and App Secret

3. **Configure Backend**
   ```bash
   # Edit backend/.env
   META_APP_ID=your_app_id_here
   META_APP_SECRET=your_app_secret_here
   META_REDIRECT_URI=http://localhost:3000/ads/meta/callback
   ```

4. **Connect in SKOPE**
   - Go to Ad Integrations page
   - Click "Connect Real Account" for Meta
   - Authorize permissions:
     - ads_management
     - ads_read
     - business_management
     - pages_manage_ads
   - Select your Ad Account
   - Done!

#### Required Permissions
- `ads_management` - Create and manage ads
- `ads_read` - Read campaign performance
- `business_management` - Access Business Manager
- `pages_manage_ads` - Run ads from your Page
- `instagram_basic` - Instagram integration
- `whatsapp_business_management` - WhatsApp ads

### Google Ads Setup

#### Prerequisites
1. **Google Ads Account**
   - Go to [ads.google.com](https://ads.google.com)
   - Create an account
   - Complete billing setup
   - Note your Customer ID (format: 123-456-7890)

2. **Enable Google Ads API**
   - Go to [console.cloud.google.com](https://console.cloud.google.com)
   - Create a new project
   - Enable "Google Ads API"
   - Create OAuth 2.0 credentials

3. **Configure Backend**
   ```bash
   # Edit backend/.env
   GOOGLE_CLIENT_ID=your_client_id_here
   GOOGLE_CLIENT_SECRET=your_client_secret_here
   GOOGLE_REDIRECT_URI=http://localhost:3000/ads/google/callback
   ```

4. **Connect in SKOPE**
   - Go to Ad Integrations page
   - Click "Connect Real Account" for Google
   - Sign in with Google account
   - Grant permissions
   - Select Ad Account
   - Done!

#### Required Scopes
- `https://www.googleapis.com/auth/adwords` - Manage Google Ads
- `https://www.googleapis.com/auth/analytics.readonly` - Read Analytics

---

## 🚀 Campaign Management

### Creating a Campaign

1. **Navigate to Marketing**
   - Click "Marketing" in sidebar
   - Click "New Campaign" button

2. **Choose Platform**
   - Meta (Facebook/Instagram/WhatsApp)
   - Google Ads

3. **Select Template**

   **Meta Templates:**
   - Store Visit Campaign - Drive foot traffic
   - Lead Form Campaign - Collect customer info
   - WhatsApp Click Campaign - Start conversations
   - Offer/Festival Campaign - Promote sales
   - Product Catalog Campaign - Showcase products

   **Google Templates:**
   - Local Search Ads - Appear in local searches
   - Performance Max - Automated optimization
   - Display Remarketing - Retarget visitors
   - YouTube Local Awareness - Video ads

4. **Configure Campaign**
   ```
   Campaign Name: Summer Sale 2025
   Objective: Sales
   Daily Budget: ₹500-5000
   Duration: Start and end dates
   ```

5. **Target Audience**
   ```
   Location: Your city + radius (5-50 km)
   Age: 18-65
   Gender: All/Male/Female
   Interests: Select relevant categories
   ```

6. **Create Ad Content**
   ```
   Headline: "50% Off Summer Collection!"
   Description: "Limited time offer. Shop now!"
   Call-to-Action: Shop Now / Learn More / Sign Up
   ```

7. **Upload Creative Assets**
   - Images: 1080x1080 px (square) or 1200x628 px (landscape)
   - Videos: MP4, max 4GB
   - Logo: PNG with transparent background

8. **Review & Submit**
   - Campaign goes to "Pending Approval" status
   - Store Manager or Super Admin approves
   - Campaign launches to platform

### Campaign Status Flow

```
DRAFT → PENDING_APPROVAL → APPROVED → ACTIVE → COMPLETED
                ↓
            REJECTED
```

### Managing Active Campaigns

**View Performance:**
- Go to Marketing → Campaigns tab
- Click on any campaign
- See real-time metrics:
  - Impressions
  - Clicks
  - CTR (Click-through rate)
  - CPC (Cost per click)
  - Conversions
  - ROAS (Return on ad spend)

**Pause/Resume:**
- Click campaign
- Click "Pause" or "Resume" button
- Changes sync to platform immediately

**Edit Campaign:**
- Click "Edit" button
- Modify budget, audience, or creative
- Save changes
- Re-approval may be required

**Delete Campaign:**
- Click "Delete" button
- Confirm deletion
- Campaign stops on platform

---

## 👥 Audience Management

### Creating Custom Audiences

1. **Navigate to Marketing → Integrations**
2. **Click "Create Audience"**
3. **Choose Audience Type:**
   - **Past Buyers** - Customers who purchased in last X days
   - **High Value** - Customers with purchases > ₹X
   - **Cart Abandoners** - Left items in cart
   - **Inactive** - Haven't purchased in X days
   - **Birthday** - Upcoming birthdays
   - **Location-based** - Specific areas

4. **Set Criteria:**
   ```
   Name: VIP Customers
   Type: High Value
   Min Purchase: ₹50,000
   Platform: Meta
   ```

5. **Sync to Platform:**
   - Click "Sync" button
   - Audience uploads to Meta/Google
   - Use in campaigns

### Audience Segments

**Pre-built Segments:**
- VIP Customers (LTV > ₹50,000)
- Regular Customers (2-5 purchases)
- New Customers (First purchase < 30 days)
- Abandoned Carts (Last 24 hours)
- Inactive (No purchase > 90 days)

**Custom Segments:**
- Create your own rules
- Combine multiple criteria
- Auto-update daily

---

## 📊 Analytics & Reporting

### Campaign Analytics

**Key Metrics:**
- **Impressions** - How many times ad was shown
- **Reach** - Unique people who saw ad
- **Clicks** - Number of clicks
- **CTR** - Click-through rate (%)
- **CPC** - Cost per click (₹)
- **Conversions** - Sales attributed to ad
- **Revenue** - Total revenue from ad
- **ROAS** - Return on ad spend (X:1)

### Performance Dashboard

**Overview Stats:**
- Total campaigns
- Active campaigns
- Total spend
- Total clicks
- Total leads
- Overall ROAS

**Campaign Comparison:**
- Compare multiple campaigns
- Identify best performers
- Optimize budget allocation

**Time-based Analysis:**
- Daily performance trends
- Weekly summaries
- Monthly reports

---

## 💡 Best Practices

### Campaign Optimization

1. **Start Small**
   - Begin with ₹500-1000/day budget
   - Test different audiences
   - Scale winners

2. **A/B Testing**
   - Test 2-3 ad variations
   - Different headlines
   - Different images
   - Compare performance

3. **Audience Targeting**
   - Start broad, then narrow
   - Use lookalike audiences
   - Exclude converters

4. **Creative Quality**
   - High-resolution images
   - Clear call-to-action
   - Mobile-optimized
   - Follow platform guidelines

5. **Budget Management**
   - Set daily limits
   - Monitor ROAS
   - Pause underperformers
   - Increase budget on winners

### Meta Ads Tips

- **Facebook Feed** - Best for awareness
- **Instagram Stories** - Best for engagement
- **WhatsApp** - Best for direct communication
- **Carousel Ads** - Showcase multiple products
- **Video Ads** - Higher engagement rates

### Google Ads Tips

- **Search Ads** - High intent, high conversion
- **Display Ads** - Brand awareness
- **YouTube Ads** - Video storytelling
- **Performance Max** - Automated optimization
- **Local Campaigns** - Drive store visits

---

## 🔧 Troubleshooting

### Connection Issues

**Meta Connection Failed:**
- Check App ID and Secret in .env
- Verify redirect URI matches
- Ensure Business Manager access
- Check token expiration

**Google Connection Failed:**
- Verify OAuth credentials
- Check API is enabled
- Confirm redirect URI
- Review granted permissions

### Campaign Not Launching

**Common Issues:**
- Insufficient budget
- Audience too small (< 1000)
- Creative doesn't meet guidelines
- Payment method not set up
- Account suspended

**Solutions:**
- Increase budget to minimum
- Broaden audience targeting
- Review creative guidelines
- Add payment method in platform
- Contact platform support

### Low Performance

**If ROAS < 2:**
- Review audience targeting
- Improve ad creative
- Test different offers
- Adjust bidding strategy
- Check landing page

**If CTR < 1%:**
- Improve headline
- Use better images
- Stronger call-to-action
- Test different formats

---

## 📋 Campaign Checklist

### Before Launch
- [ ] Platform account connected
- [ ] Payment method added
- [ ] Creative assets uploaded
- [ ] Audience defined
- [ ] Budget set
- [ ] Campaign reviewed
- [ ] Approval obtained

### After Launch
- [ ] Monitor first 24 hours
- [ ] Check for errors
- [ ] Review initial metrics
- [ ] Adjust if needed
- [ ] Set up tracking
- [ ] Schedule reports

### Weekly Review
- [ ] Check ROAS
- [ ] Review spend
- [ ] Analyze conversions
- [ ] Optimize audience
- [ ] Test new creatives
- [ ] Scale or pause

---

## 🎓 Training Resources

### Meta Blueprint
- [Meta Business Help Center](https://www.facebook.com/business/help)
- [Meta Blueprint Courses](https://www.facebook.com/business/learn)

### Google Skillshop
- [Google Ads Help](https://support.google.com/google-ads)
- [Google Skillshop](https://skillshop.withgoogle.com)

### SKOPE Support
- Check documentation in app
- Contact support team
- Join community forum

---

## 🚀 Quick Start Guide

### 5-Minute Setup (Demo Mode)

1. Open SKOPE ERP
2. Go to "Ad Integrations"
3. Click "Try Demo Mode (Free)" for Meta
4. Click "Try Demo Mode (Free)" for Google
5. Go to "Marketing" page
6. View your demo campaigns!

### 30-Minute Setup (Real Accounts)

1. Create Meta Business account (10 min)
2. Create Google Ads account (10 min)
3. Configure .env file (5 min)
4. Connect accounts in SKOPE (5 min)
5. Create first campaign!

---

## 📞 Support

**Need Help?**
- Email: support@skope-erp.com
- Phone: +91-XXXX-XXXXXX
- Live Chat: Available in app

**Platform Support:**
- Meta: [facebook.com/business/help](https://facebook.com/business/help)
- Google: [support.google.com/google-ads](https://support.google.com/google-ads)

---

## ✅ Summary

You now have:
- ✅ Full marketing automation
- ✅ Google Ads integration
- ✅ Meta Ads integration
- ✅ Campaign management
- ✅ Audience targeting
- ✅ Performance analytics
- ✅ Free demo mode
- ✅ Real account support

**Start with Demo Mode** to learn the system, then connect real accounts when ready!

Happy Marketing! 🚀
