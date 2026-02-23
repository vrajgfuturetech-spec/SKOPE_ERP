# ⚡ QUICK DEPLOY GUIDE

## 🚀 Deploy in 3 Steps (10 Minutes)

### Step 1: Push to GitHub (1 minute)
```bash
git add .
git commit -m "Ready for deployment"
git push origin main
```

### Step 2: Create Blueprint on Render (2 minutes)
1. Go to https://dashboard.render.com
2. Click **"New +"** → **"Blueprint"**
3. Connect your GitHub repository
4. Select repository: **Store_management**
5. Branch: **main**
6. Click **"Apply"**

### Step 3: Wait for Deployment (7 minutes)
- Backend deploys: ~5 minutes
- Frontend deploys: ~3 minutes
- Both services will be live!

---

## 🌐 Your Live URLs

### Backend
```
https://skope-erp-backend.onrender.com
```

### Frontend
```
https://skope-erp-frontend.onrender.com
```

### Login
```
Username: admin@store.com
Password: admin123
```

---

## ✅ Quick Verify

### 1. Check Backend
```bash
curl https://skope-erp-backend.onrender.com/health
```
Should return: `{"status": "healthy"}`

### 2. Check Frontend
Open: https://skope-erp-frontend.onrender.com
Should show: Login page

### 3. Test Login
Login with admin credentials
Should show: Dashboard with data

---

## 🐛 Quick Troubleshooting

### Backend Failed?
- Check logs in Render Dashboard
- Verify environment variables are set
- Wait 5 minutes and try again

### Frontend Failed?
- Check logs in Render Dashboard
- Verify VITE_API_URL is correct
- Clear browser cache

### Can't Login?
- Verify backend is running (health check)
- Check browser console for errors
- Verify credentials are correct

---

## 📚 Full Documentation

- **Complete Guide:** ✅_DEPLOYMENT_READY.md
- **Detailed Setup:** RENDER_DEPLOYMENT_FIXED.md
- **Project Info:** PROJECT_STATUS.md

---

## 🎯 That's It!

**3 steps. 10 minutes. Done!** 🎉

---

**Status:** ✅ READY TO DEPLOY  
**Time:** ~10 minutes  
**Difficulty:** Easy
