# 🔗 CONNECT FRONTEND TO BACKEND

## ✅ Both Services Are Deployed!

**Backend:** https://skope-erp-backend-h1r5.onrender.com  
**Frontend:** https://skope-erp-frontend-e8qd.onrender.com

Now we need to connect them!

---

## 🔧 FIX: Update Frontend Environment Variable

### Step 1: Go to Frontend Settings

1. Go to https://dashboard.render.com
2. Click on **skope-erp-frontend** service
3. Click **"Environment"** tab in the left sidebar

### Step 2: Update VITE_API_URL

Find the environment variable `VITE_API_URL` and update it to:

```
VITE_API_URL=https://skope-erp-backend-h1r5.onrender.com
```

**Important:** Remove any trailing slash!

### Step 3: Save Changes

1. Click **"Save Changes"** button
2. Frontend will automatically redeploy (takes 2-3 minutes)
3. Wait for deployment to complete

---

## ✅ Verify Connection

### 1. Test Backend Health

```bash
curl https://skope-erp-backend-h1r5.onrender.com/health
```

**Expected Response:**
```json
{"status": "healthy"}
```

**Note:** May take 30-60 seconds on first request (free tier wakes up)

### 2. Test Frontend

1. Open: https://skope-erp-frontend-e8qd.onrender.com
2. Wait for page to load (may take 60 seconds first time)
3. You should see the login page

### 3. Test Login

**Credentials:**
- Username: `admin@store.com`
- Password: `admin123`

**Expected:** Dashboard loads with data

---

## 🐛 If Still Not Connected

### Check Backend CORS

The backend should allow all origins. Let me verify the CORS configuration is correct.

### Check Frontend Environment Variable

1. Go to Frontend service
2. Click "Environment" tab
3. Verify `VITE_API_URL` is exactly:
   ```
   https://skope-erp-backend-h1r5.onrender.com
   ```
4. No trailing slash!
5. No extra spaces!

### Check Browser Console

1. Open frontend in browser
2. Press F12 to open Developer Tools
3. Go to "Console" tab
4. Look for any errors
5. Check "Network" tab for failed API calls

---

## 📋 Quick Checklist

- [ ] Backend is running (check health endpoint)
- [ ] Frontend is running (page loads)
- [ ] `VITE_API_URL` is set correctly
- [ ] No trailing slash in URL
- [ ] Frontend redeployed after env var change
- [ ] Waited 60 seconds for services to wake up
- [ ] Can see login page
- [ ] Can login successfully

---

## 🎯 Expected Behavior

### First Request (Cold Start)
1. Visit frontend URL
2. Wait 30-60 seconds (services waking up)
3. Login page appears
4. Login with credentials
5. Wait another 30 seconds (backend processing)
6. Dashboard loads with data

### Subsequent Requests
- Much faster (services are awake)
- Login takes 2-3 seconds
- Dashboard loads immediately

---

## 💡 Pro Tip: Keep Services Awake

Use UptimeRobot (free) to ping both services every 14 minutes:

1. Sign up: https://uptimerobot.com
2. Add monitor for backend:
   - URL: `https://skope-erp-backend-h1r5.onrender.com/health`
   - Interval: 14 minutes
3. Add monitor for frontend:
   - URL: `https://skope-erp-frontend-e8qd.onrender.com`
   - Interval: 14 minutes

This keeps both services awake and responsive!

---

## 🔄 If You Need to Redeploy

### Backend
1. Go to backend service
2. Click "Manual Deploy"
3. Select "Clear build cache & deploy"
4. Wait 5 minutes

### Frontend
1. Go to frontend service
2. Click "Manual Deploy"
3. Select "Clear build cache & deploy"
4. Wait 3 minutes

---

## 📞 Still Having Issues?

### Check Backend Logs
1. Go to backend service
2. Click "Logs" tab
3. Look for errors
4. Check if server started successfully

### Check Frontend Logs
1. Go to frontend service
2. Click "Logs" tab
3. Look for build errors
4. Check if serve started successfully

### Common Issues

**Issue:** "Cannot connect to backend"
- **Solution:** Wait 60 seconds for backend to wake up

**Issue:** "CORS error"
- **Solution:** Backend CORS is configured to allow all origins, should work

**Issue:** "Login fails"
- **Solution:** Check backend logs, verify database was created

---

## ✅ Success Indicators

When everything is working:

1. ✅ Backend health check returns `{"status": "healthy"}`
2. ✅ Frontend loads and shows login page
3. ✅ Can login with admin credentials
4. ✅ Dashboard displays with sample data
5. ✅ All navigation works
6. ✅ No errors in browser console

---

**Your URLs:**
- **Backend:** https://skope-erp-backend-h1r5.onrender.com
- **Frontend:** https://skope-erp-frontend-e8qd.onrender.com
- **Login:** admin@store.com / admin123

**Just update the VITE_API_URL and you're done!** 🚀
