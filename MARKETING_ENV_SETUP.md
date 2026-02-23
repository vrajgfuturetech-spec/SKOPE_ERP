# Marketing Integration Environment Setup

## Quick Start (Demo Mode - No Configuration Needed!)

For testing without real ads, you don't need any API keys. Just:
1. Run `ENABLE_MARKETING_DEMO.bat`
2. Go to Ad Integrations page
3. Click "Try Demo Mode (Free)"
4. Done!

---

## Production Setup (Real Ads)

### Meta (Facebook/Instagram/WhatsApp) Configuration

#### Step 1: Create Meta App

1. Go to [developers.facebook.com](https://developers.facebook.com)
2. Click "My Apps" → "Create App"
3. Choose "Business" type
4. Fill in details:
   - App Name: "SKOPE ERP Marketing"
   - Contact Email: your-email@example.com
5. Click "Create App"

#### Step 2: Add Marketing API

1. In your app dashboard, click "Add Product"
2. Find "Marketing API" and click "Set Up"
3. Complete the setup wizard

#### Step 3: Get Credentials

1. Go to Settings → Basic
2. Copy your **App ID**
3. Click "Show" to reveal **App Secret**
4. Save both securely

#### Step 4: Configure OAuth Redirect

1. Go to Settings → Basic
2. Scroll to "App Domains"
3. Add: `localhost` (for development)
4. Go to Products → Facebook Login → Settings
5. Add Valid OAuth Redirect URIs:
   ```
   http://localhost:3000/ads/meta/callback
   https://yourdomain.com/ads/meta/callback
   ```

#### Step 5: Request Permissions

1. Go to App Review → Permissions and Features
2. Request these permissions:
   - `ads_management` - Required
   - `ads_read` - Required
   - `business_management` - Required
   - `pages_manage_ads` - Required
   - `pages_read_engagement` - Optional
   - `instagram_basic` - Optional
   - `instagram_manage_insights` - Optional
   - `whatsapp_business_management` - Optional

3. Fill out the permission request form
4. Wait for approval (usually 1-3 days)

#### Step 6: Update Backend .env

Edit `backend/.env`:

```env
# Meta (Facebook) Ads Configuration
META_APP_ID=your_app_id_here
META_APP_SECRET=your_app_secret_here
META_REDIRECT_URI=http://localhost:3000/ads/meta/callback

# For production, use your domain:
# META_REDIRECT_URI=https://yourdomain.com/ads/meta/callback
```

---

### Google Ads Configuration

#### Step 1: Create Google Cloud Project

1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Click "Select a project" → "New Project"
3. Name: "SKOPE ERP Marketing"
4. Click "Create"

#### Step 2: Enable Google Ads API

1. In your project, go to "APIs & Services" → "Library"
2. Search for "Google Ads API"
3. Click on it and click "Enable"
4. Also enable "Google Analytics Data API" (optional)

#### Step 3: Create OAuth Credentials

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. If prompted, configure OAuth consent screen:
   - User Type: External
   - App name: "SKOPE ERP"
   - User support email: your-email@example.com
   - Developer contact: your-email@example.com
   - Scopes: Add these:
     - `https://www.googleapis.com/auth/adwords`
     - `https://www.googleapis.com/auth/analytics.readonly`
4. Application type: "Web application"
5. Name: "SKOPE ERP Marketing"
6. Authorized redirect URIs:
   ```
   http://localhost:3000/ads/google/callback
   https://yourdomain.com/ads/google/callback
   ```
7. Click "Create"
8. Copy **Client ID** and **Client Secret**

#### Step 4: Get Google Ads Customer ID

1. Go to [ads.google.com](https://ads.google.com)
2. Sign in with your Google account
3. Create an account if you don't have one
4. Your Customer ID is at the top (format: 123-456-7890)
5. Complete billing setup

#### Step 5: Update Backend .env

Edit `backend/.env`:

```env
# Google Ads Configuration
GOOGLE_CLIENT_ID=your_client_id_here.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your_client_secret_here
GOOGLE_REDIRECT_URI=http://localhost:3000/ads/google/callback

# For production, use your domain:
# GOOGLE_REDIRECT_URI=https://yourdomain.com/ads/google/callback
```

---

## Complete .env File Example

Here's a complete example of `backend/.env`:

```env
# Database
DATABASE_URL=sqlite:///./skope_erp.db

# JWT Secret
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Meta (Facebook) Ads Configuration
META_APP_ID=1234567890123456
META_APP_SECRET=abcdef1234567890abcdef1234567890
META_REDIRECT_URI=http://localhost:3000/ads/meta/callback

# Google Ads Configuration
GOOGLE_CLIENT_ID=123456789012-abcdefghijklmnop.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-abcdefghijklmnopqrstuvwx
GOOGLE_REDIRECT_URI=http://localhost:3000/ads/google/callback

# Optional: Email Configuration (for notifications)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Optional: SMS Configuration (for SMS campaigns)
SMS_API_KEY=your-sms-api-key
SMS_SENDER_ID=SKOPE

# Optional: WhatsApp Business API
WHATSAPP_API_KEY=your-whatsapp-api-key
WHATSAPP_PHONE_NUMBER_ID=your-phone-number-id
```

---

## Testing Your Configuration

### Test Meta Connection

1. Start your backend: `cd backend && python -m uvicorn app.main:app --reload`
2. Start your frontend: `cd frontend && npm run dev`
3. Open http://localhost:3000
4. Login to your account
5. Go to "Ad Integrations"
6. Click "Connect Real Account" for Meta
7. You should be redirected to Facebook
8. Authorize the app
9. You should be redirected back with success message

### Test Google Connection

1. Follow same steps as Meta
2. Click "Connect Real Account" for Google
3. Sign in with Google
4. Grant permissions
5. You should be redirected back with success message

---

## Troubleshooting

### Meta Connection Issues

**Error: "Invalid OAuth redirect URI"**
- Solution: Check that redirect URI in Meta app settings matches exactly
- Must include protocol (http:// or https://)
- No trailing slash

**Error: "App not approved for ads_management"**
- Solution: Submit app for review in Meta App Dashboard
- Provide detailed use case
- May take 1-3 days for approval

**Error: "Invalid App ID or Secret"**
- Solution: Double-check credentials in .env file
- Make sure no extra spaces
- Restart backend after changing .env

### Google Connection Issues

**Error: "redirect_uri_mismatch"**
- Solution: Add exact redirect URI to Google Cloud Console
- Check for typos
- Must match exactly (including http/https)

**Error: "Access blocked: This app's request is invalid"**
- Solution: Configure OAuth consent screen
- Add required scopes
- Verify app is not in testing mode (or add test users)

**Error: "API not enabled"**
- Solution: Enable Google Ads API in Google Cloud Console
- Go to APIs & Services → Library
- Search and enable "Google Ads API"

### General Issues

**Backend not starting:**
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

**Frontend not starting:**
```bash
cd frontend
npm install
npm run dev
```

**Database errors:**
```bash
cd backend
python init_db.py
```

---

## Security Best Practices

### Production Deployment

1. **Use HTTPS**
   - Never use HTTP in production
   - Get SSL certificate (Let's Encrypt is free)
   - Update redirect URIs to https://

2. **Secure Environment Variables**
   - Never commit .env to git
   - Use environment variable management service
   - Rotate secrets regularly

3. **API Key Security**
   - Store in secure vault (AWS Secrets Manager, Azure Key Vault)
   - Use different keys for dev/staging/production
   - Monitor API usage for anomalies

4. **Access Control**
   - Limit who can create campaigns
   - Require approval for high-budget campaigns
   - Set spending limits

5. **Monitoring**
   - Set up alerts for high spending
   - Monitor ROAS daily
   - Review campaign performance weekly

---

## Cost Management

### Meta Ads Costs

- **Minimum Daily Budget**: ₹40 (varies by country)
- **Recommended Starting Budget**: ₹500-1000/day
- **Average CPC**: ₹5-20 (depends on industry)
- **Average CPM**: ₹50-200

### Google Ads Costs

- **Minimum Daily Budget**: No minimum
- **Recommended Starting Budget**: ₹500-2000/day
- **Average CPC**: ₹10-50 (depends on keywords)
- **Average CPM**: ₹100-500

### Budget Recommendations

**Small Business (₹10,000-50,000/month)**
- Start with ₹500/day
- Test 2-3 campaigns
- Focus on one platform
- Optimize for conversions

**Medium Business (₹50,000-2,00,000/month)**
- ₹1,500-3,000/day
- Run 5-10 campaigns
- Use both platforms
- A/B test creatives

**Large Business (₹2,00,000+/month)**
- ₹5,000+/day
- Multiple campaigns per platform
- Advanced targeting
- Dedicated marketing team

---

## Next Steps

1. ✅ Choose Demo Mode or Real Accounts
2. ✅ Configure .env if using real accounts
3. ✅ Test connections
4. ✅ Create first campaign
5. ✅ Monitor performance
6. ✅ Optimize and scale

**Need Help?**
- Check the main guide: `📱_COMPLETE_MARKETING_ADS_GUIDE.md`
- Contact support: support@skope-erp.com
- Join community forum

---

## Quick Reference

### Meta App Dashboard
https://developers.facebook.com/apps

### Google Cloud Console
https://console.cloud.google.com

### Meta Business Manager
https://business.facebook.com

### Google Ads
https://ads.google.com

### SKOPE ERP Marketing
http://localhost:3000/marketing (after setup)

---

**Remember**: Start with Demo Mode to learn the system risk-free!
