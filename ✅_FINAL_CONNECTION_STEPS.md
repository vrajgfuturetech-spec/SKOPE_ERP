# ✅ Final Steps to Connect Your Services

## What I Just Fixed

I've updated your configuration files to use the correct URLs for your new Render deployment:

1. **render.yaml** - Updated `VITE_API_URL` to point to your new backend
2. **backend/app/main.py** - Added your frontend URL to CORS allowed origins

## Your Deployment URLs

- **Frontend**: `https://skope-erp-frontend-e8qd.onrender.com`
- **Backend**: `https://skope-erp-backend-h1r5.onrender.com`

## Option 1: Quick Fix (No Code Push) - RECOMMENDED

This is the fastest way to connect your services:

### Step 1: Update Frontend Environment Variable
1. Go to https://dashboard.render.com
2. Click on **skope-erp-frontend** service
3. Click **Environment** tab
4. Find `VITE_API_URL` variable
5. Change value to: `https://skope-erp-backend-h1r5.onrender.com`
6. Click **Save Changes**
7. Wait 2-3 minutes for automatic redeployment

### Step 2: Test Your Application
1. Open: `https://skope-erp-frontend-e8qd.onrender.com`
2. Login with:
   - Email: `admin@store.com`
   - Password: `admin123`
3. ✅ Done! Your services are now connected!

---

## Option 2: Push Updated Code (Better for Future)

If you want the correct configuration in your code for future deployments:

### Step 1: Push Updates to GitHub
Run the batch file:
```
PUSH_UPDATES_TO_RENDER.bat
```

Or manually:
```bash
git add render.yaml backend/app/main.py
git commit -m "Connect frontend and backend services"
git push origin main
```

### Step 2: Wait for Automatic Redeployment
- Render will automatically detect the push
- Both services will redeploy (3-5 minutes)
- Watch the logs in Render Dashboard

### Step 3: Verify Environment Variable
After redeployment, check that frontend has:
- `VITE_API_URL` = `https://skope-erp-backend-h1r5.onrender.com`

If not, manually update it in Render Dashboard (see Option 1)

### Step 4: Test Your Application
Same as Option 1 Step 2

---

## What Changed in the Code

### render.yaml
```yaml
envVars:
  - key: VITE_API_URL
    value: https://skope-erp-backend-h1r5.onrender.com  # ← Updated to your new backend URL
```

### backend/app/main.py
```python
allowed_origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "https://skope-erp-frontend-e8qd.onrender.com",  # ← Added your frontend URL
]
```

---

## Verify Everything is Working

### 1. Check Backend Health
Open: `https://skope-erp-backend-h1r5.onrender.com/health`

Should return:
```json
{"status": "healthy"}
```

### 2. Check Frontend Loads
Open: `https://skope-erp-frontend-e8qd.onrender.com`

Should show the login page

### 3. Check API Connection
1. Open frontend URL
2. Press F12 to open browser console
3. Try to login
4. Look for API requests to `https://skope-erp-backend-h1r5.onrender.com`
5. Should see successful responses (status 200)

---

## Default Login Credentials

**Admin Account:**
- Email: `admin@store.com`
- Password: `admin123`
- Full access to all features

**Manager Account:**
- Email: `manager@store.com`
- Password: `manager123`
- Limited access

---

## Troubleshooting

### "Cannot connect to server" error
- ✅ Check `VITE_API_URL` is set correctly in Render Dashboard
- ✅ No trailing slash in the URL
- ✅ Wait for frontend redeployment to complete
- ✅ Clear browser cache (Ctrl+Shift+Delete)

### CORS errors in browser console
- ✅ Push the updated `backend/app/main.py` to GitHub
- ✅ Wait for backend to redeploy
- ✅ Clear browser cache

### Backend shows "Service Unavailable"
- ✅ Free tier services sleep after 15 minutes of inactivity
- ✅ First request will wake it up (takes 30-60 seconds)
- ✅ Refresh the page after waiting

### Login not working
- ✅ Check backend logs in Render Dashboard
- ✅ Verify database was initialized (check backend logs for "Created admin user")
- ✅ Try the health endpoint first to ensure backend is responding

---

## Important Notes

1. **Free Tier Limitations:**
   - Services sleep after 15 minutes of inactivity
   - First request after sleep takes 30-60 seconds
   - 750 build minutes per month (you're on a new account now)

2. **Environment Variables:**
   - Changes to environment variables trigger automatic redeployment
   - Always wait for redeployment to complete before testing

3. **Database:**
   - Backend uses SQLite database
   - Database is reset on each deployment (by design in current setup)
   - Admin user is created automatically on startup

---

## Next Steps After Connection

Once your services are connected and working:

1. **Test all features:**
   - Dashboard
   - Inventory management
   - Sales tracking
   - Customer management
   - Marketing campaigns
   - Analytics

2. **Customize your store:**
   - Update store information
   - Add products
   - Configure marketing integrations

3. **Create additional users:**
   - Add staff members
   - Assign roles and permissions

---

## Need More Help?

Check these files for detailed guides:
- `🔗_CONNECT_YOUR_SERVICES_NOW.md` - Quick connection guide
- `RENDER_DEPLOYMENT_GUIDE.md` - Full deployment documentation
- `TROUBLESHOOTING.md` - Common issues and solutions
- `API_DOCUMENTATION.md` - API endpoints reference

---

**You're almost there! Just update the environment variable in Render Dashboard and you'll be good to go! 🚀**
