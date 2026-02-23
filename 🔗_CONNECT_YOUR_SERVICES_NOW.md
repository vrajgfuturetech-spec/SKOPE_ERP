# 🔗 Connect Your Frontend and Backend Services

## Current Status
✅ Backend deployed: `https://skope-erp-backend-h1r5.onrender.com`
✅ Frontend deployed: `https://skope-erp-frontend-e8qd.onrender.com`
❌ Services NOT connected yet

## Quick Fix - Update Frontend Environment Variable

### Step 1: Go to Render Dashboard
1. Open https://dashboard.render.com
2. Click on your **skope-erp-frontend** service

### Step 2: Update Environment Variable
1. Click on **Environment** tab in the left sidebar
2. Find the `VITE_API_URL` variable
3. Update its value to: `https://skope-erp-backend-h1r5.onrender.com`
   - ⚠️ **NO trailing slash!**
4. Click **Save Changes**

### Step 3: Wait for Redeployment
- Frontend will automatically redeploy (takes 2-3 minutes)
- Watch the **Logs** tab to see deployment progress
- Wait for "Your service is live" message

### Step 4: Test Your Application
1. Open: `https://skope-erp-frontend-e8qd.onrender.com`
2. Login with:
   - Email: `admin@store.com`
   - Password: `admin123`
3. You should now be able to access all features!

## Alternative: Update Backend CORS (if needed)

If you still have connection issues after updating the frontend, update backend CORS:

1. Go to **skope-erp-backend** service in Render Dashboard
2. Click **Environment** tab
3. Add new environment variable:
   - Key: `FRONTEND_URL`
   - Value: `https://skope-erp-frontend-e8qd.onrender.com`
4. Save and wait for backend to redeploy

## Verify Connection

### Check Backend Health
Open: `https://skope-erp-backend-h1r5.onrender.com/health`

Should return:
```json
{"status": "healthy"}
```

### Check Frontend Connection
1. Open frontend URL
2. Open browser console (F12)
3. Look for API requests to backend
4. Should see successful connections to backend URL

## Default Login Credentials

- **Admin Account**
  - Email: `admin@store.com`
  - Password: `admin123`

- **Manager Account**
  - Email: `manager@store.com`
  - Password: `manager123`

## Troubleshooting

### Frontend shows "Cannot connect to server"
- Check that `VITE_API_URL` is set correctly (no trailing slash)
- Wait for frontend redeployment to complete
- Clear browser cache and reload

### Backend not responding
- Check backend logs in Render Dashboard
- Verify backend service is running (not sleeping)
- Free tier services sleep after 15 minutes of inactivity

### CORS errors in browser console
- Add `FRONTEND_URL` environment variable to backend
- Redeploy backend service
- Clear browser cache

## Need Help?
- Check backend logs: Render Dashboard → skope-erp-backend → Logs
- Check frontend logs: Render Dashboard → skope-erp-frontend → Logs
- Test backend directly: `https://skope-erp-backend-h1r5.onrender.com/health`
