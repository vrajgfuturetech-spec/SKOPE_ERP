# 🚨 MANUAL DEPLOYMENT GUIDE - RENDER

## ⚠️ Blueprint Issues

Render Blueprint is having issues because:
1. Free tier plans have changed
2. Service types can't be changed once created
3. Existing services conflict with new configuration

## ✅ SOLUTION: Manual Deployment

Deploy each service manually instead of using Blueprint.

---

## 🗑️ STEP 0: Delete Existing Services (If Any)

If you have existing services, delete them first:

1. Go to https://dashboard.render.com
2. Click on `skope-erp-backend` (if exists)
3. Click "Settings" → Scroll down → "Delete Service"
4. Click on `skope-erp-frontend` (if exists)
5. Click "Settings" → Scroll down → "Delete Service"

---

## 🚀 STEP 1: Deploy Backend

### 1.1 Create Web Service

1. Go to https://dashboard.render.com
2. Click **"New +"** → **"Web Service"**
3. Click **"Build and deploy from a Git repository"**
4. Click **"Connect account"** (if not connected)
5. Find and select your repository: **Store_management**
6. Click **"Connect"**

### 1.2 Configure Backend

Fill in these settings:

```
Name: skope-erp-backend
Region: Oregon (US West)
Branch: main
Root Directory: backend
Runtime: Python 3
Build Command: pip install --upgrade pip && pip install -r requirements.txt
Start Command: python setup_and_seed.py --reset && uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### 1.3 Select Plan

- **Free Plan:** Not available for web services anymore
- **Starter Plan:** $7/month (recommended)
- **Or use trial:** 90-day free trial available

### 1.4 Add Environment Variables

Click **"Advanced"** → **"Add Environment Variable"**

Add these variables:

```
PYTHON_VERSION = 3.11.0
DATABASE_URL = sqlite:///./skope_erp.db
SECRET_KEY = [Click "Generate" button]
ALGORITHM = HS256
ACCESS_TOKEN_EXPIRE_MINUTES = 1440
RENDER = true
```

### 1.5 Configure Health Check

```
Health Check Path: /health
```

### 1.6 Deploy

1. Click **"Create Web Service"**
2. Wait 5-7 minutes for deployment
3. Check logs for success

---

## 🎨 STEP 2: Deploy Frontend

### 2.1 Create Static Site

1. Go to https://dashboard.render.com
2. Click **"New +"** → **"Static Site"**
3. Click **"Build and deploy from a Git repository"**
4. Select your repository: **Store_management**
5. Click **"Connect"**

### 2.2 Configure Frontend

Fill in these settings:

```
Name: skope-erp-frontend
Branch: main
Root Directory: frontend
Build Command: npm install && npm run build
Publish Directory: ./dist
```

### 2.3 Add Environment Variables

Click **"Advanced"** → **"Add Environment Variable"**

Add these variables:

```
NODE_VERSION = 18.17.0
VITE_API_URL = https://skope-erp-backend.onrender.com
```

**⚠️ IMPORTANT:** Replace `skope-erp-backend` with your actual backend service name if different!

### 2.4 Configure Redirects

Render will automatically use the `_redirects` file in `frontend/public/`

No additional configuration needed!

### 2.5 Deploy

1. Click **"Create Static Site"**
2. Wait 3-5 minutes for deployment
3. Check logs for success

---

## ✅ STEP 3: Verify Deployment

### 3.1 Check Backend

1. Go to your backend service in Render Dashboard
2. Copy the URL (e.g., `https://skope-erp-backend.onrender.com`)
3. Test health endpoint:

```bash
curl https://skope-erp-backend.onrender.com/health
```

**Expected Response:**
```json
{"status": "healthy"}
```

### 3.2 Check API Docs

Visit: `https://skope-erp-backend.onrender.com/docs`

Should show interactive API documentation.

### 3.3 Check Frontend

1. Go to your frontend service in Render Dashboard
2. Copy the URL (e.g., `https://skope-erp-frontend.onrender.com`)
3. Open in browser

Should show login page.

### 3.4 Test Login

1. Open frontend URL
2. Enter credentials:
   - Username: `admin@store.com`
   - Password: `admin123`
3. Click "Login"

Should redirect to dashboard with data.

---

## 🔧 STEP 4: Update Frontend Environment Variable

If backend URL is different:

1. Go to Frontend service in Render Dashboard
2. Click **"Environment"** tab
3. Find `VITE_API_URL`
4. Update to your actual backend URL
5. Click **"Save Changes"**
6. Frontend will automatically redeploy

---

## 📊 Deployment Timeline

### Backend (5-7 minutes)
- 0:00 - Build starts
- 2:00 - Installing dependencies
- 4:00 - Setting up database
- 5:00 - Starting server
- 6:00 - Health check passes
- 7:00 - Deploy complete ✅

### Frontend (3-5 minutes)
- 0:00 - Build starts
- 1:00 - Installing dependencies
- 2:00 - Building React app
- 3:00 - Generating static files
- 4:00 - Deploying to CDN
- 5:00 - Deploy complete ✅

---

## 💰 Pricing Information

### Backend (Web Service)
- **Free Tier:** No longer available for web services
- **Starter:** $7/month
  - 512 MB RAM
  - Always on
  - Custom domains
- **Trial:** 90-day free trial available for new accounts

### Frontend (Static Site)
- **Free Tier:** ✅ Available
  - 100 GB bandwidth/month
  - Global CDN
  - Custom domains
  - HTTPS included

### Total Cost
- **With Starter Backend:** $7/month
- **With Trial:** Free for 90 days

---

## 🎯 Alternative: Use Free Tier

If you want completely free hosting:

### Option 1: Use Different Platform for Backend
- **Railway:** Free tier available
- **Fly.io:** Free tier available
- **Heroku:** Free tier (with limitations)

### Option 2: Use Render Free Trial
- Sign up for 90-day free trial
- Deploy both services
- Migrate before trial ends

### Option 3: Local Backend + Deployed Frontend
- Run backend locally
- Deploy only frontend to Render (free)
- Use ngrok to expose local backend

---

## 🐛 Troubleshooting

### Backend Build Fails

**Check:**
1. `requirements.txt` is valid
2. Python version is correct
3. All dependencies are available

**Solution:**
- View build logs for specific error
- Fix the error in code
- Push to GitHub
- Render will auto-redeploy

### Frontend Build Fails

**Check:**
1. `package.json` is valid
2. Node version is correct
3. No TypeScript errors

**Solution:**
- Run `npm run build` locally first
- Fix any errors
- Push to GitHub
- Render will auto-redeploy

### Backend Won't Start

**Check:**
1. Start command is correct
2. Port is using `$PORT` variable
3. Database path is correct

**Solution:**
- Check logs for specific error
- Verify environment variables
- Check health check endpoint

### Frontend Shows Blank Page

**Check:**
1. `VITE_API_URL` is correct
2. Backend is running
3. CORS is configured

**Solution:**
- Verify backend URL in environment variables
- Check browser console for errors
- Verify backend is accessible

---

## 📝 Configuration Summary

### Backend Service
```yaml
Type: Web Service
Runtime: Python 3.11
Region: Oregon
Build: pip install --upgrade pip && pip install -r requirements.txt
Start: python setup_and_seed.py --reset && uvicorn app.main:app --host 0.0.0.0 --port $PORT
Health Check: /health
Plan: Starter ($7/month) or Trial
```

### Frontend Service
```yaml
Type: Static Site
Build: npm install && npm run build
Publish: ./dist
Plan: Free
```

---

## ✅ Success Checklist

After deployment:

- [ ] Backend service shows "Live"
- [ ] Frontend service shows "Live"
- [ ] Backend health check returns healthy
- [ ] API docs are accessible
- [ ] Frontend loads without errors
- [ ] Can login successfully
- [ ] Dashboard shows data
- [ ] All pages work
- [ ] API calls succeed
- [ ] No console errors

---

## 🎉 You're Done!

Once both services are deployed and verified:

1. ✅ Backend is live and healthy
2. ✅ Frontend is live and accessible
3. ✅ Can login and use all features
4. ✅ Application is production-ready

---

## 📞 Need Help?

### Render Support
- **Docs:** https://render.com/docs
- **Community:** https://community.render.com
- **Support:** support@render.com

### Check Logs
Always check deployment logs first:
1. Go to service in Render Dashboard
2. Click "Logs" tab
3. Look for error messages

---

## 🔄 Future Deployments

After initial setup:

1. Make code changes locally
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Your changes"
   git push origin main
   ```
3. Render automatically detects and deploys
4. Wait 5-10 minutes
5. Changes are live!

---

**Status:** ✅ MANUAL DEPLOYMENT READY  
**Time:** 15-20 minutes  
**Cost:** $7/month (or free trial)  
**Difficulty:** Easy

**START DEPLOYING NOW!** 🚀
