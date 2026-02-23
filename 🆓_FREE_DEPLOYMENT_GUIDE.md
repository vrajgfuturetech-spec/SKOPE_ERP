# 🆓 FREE DEPLOYMENT GUIDE

## ✅ 100% FREE HOSTING SOLUTION

Since Render no longer offers free tier for web services, here are **completely FREE alternatives**:

---

## 🎯 RECOMMENDED: Railway (Backend) + Vercel (Frontend)

### Why This Combo?
- ✅ **Railway:** $5 free credit/month (enough for backend)
- ✅ **Vercel:** Unlimited free hosting for frontend
- ✅ **Total Cost:** $0/month
- ✅ **Easy Setup:** 10 minutes
- ✅ **Auto-deploy:** Both platforms support it

---

## 🚀 OPTION 1: Railway + Vercel (RECOMMENDED)

### Part A: Deploy Backend on Railway (FREE)

#### Step 1: Sign Up for Railway
1. Go to https://railway.app
2. Sign up with GitHub (free account)
3. Get $5 free credit/month (renews monthly)

#### Step 2: Deploy Backend
1. Click **"New Project"**
2. Click **"Deploy from GitHub repo"**
3. Select your repository: **Store_management**
4. Click **"Add variables"**

**Add these environment variables:**
```
PYTHON_VERSION=3.11.0
DATABASE_URL=sqlite:///./skope_erp.db
SECRET_KEY=[Generate a random string]
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
RENDER=true
PORT=8000
```

5. Railway will auto-detect Python and deploy
6. Wait 5 minutes
7. Copy your backend URL (e.g., `https://skope-erp-backend.up.railway.app`)

### Part B: Deploy Frontend on Vercel (FREE)

#### Step 1: Sign Up for Vercel
1. Go to https://vercel.com
2. Sign up with GitHub (free account)
3. Completely free - no credit card needed!

#### Step 2: Deploy Frontend
1. Click **"Add New Project"**
2. Import your repository: **Store_management**
3. Configure:
   ```
   Framework Preset: Vite
   Root Directory: frontend
   Build Command: npm run build
   Output Directory: dist
   ```

4. Add environment variable:
   ```
   VITE_API_URL=https://skope-erp-backend.up.railway.app
   ```
   (Use your Railway backend URL)

5. Click **"Deploy"**
6. Wait 3 minutes
7. Your frontend is live!

### Part C: Verify
- **Backend:** https://skope-erp-backend.up.railway.app/health
- **Frontend:** https://skope-erp-frontend.vercel.app
- **Login:** admin@store.com / admin123

---

## 🚀 OPTION 2: All on Railway (FREE)

Deploy both services on Railway using the $5/month credit.

### Step 1: Deploy Backend
1. Go to https://railway.app
2. Click **"New Project"**
3. Click **"Deploy from GitHub repo"**
4. Select repository
5. Railway detects `backend/railway.toml`
6. Add environment variables (see above)
7. Deploy

### Step 2: Deploy Frontend
1. In same Railway project
2. Click **"New Service"**
3. Click **"GitHub Repo"**
4. Select same repository
5. Set root directory: `frontend`
6. Railway detects `frontend/railway.toml`
7. Add environment variable:
   ```
   VITE_API_URL=https://[your-backend-url].up.railway.app
   ```
8. Deploy

### Cost Analysis
- Backend: ~$2-3/month from $5 credit
- Frontend: ~$1-2/month from $5 credit
- **Total: FREE** (within $5 credit)

---

## 🚀 OPTION 3: Render (Frontend Only) + Railway (Backend)

### Backend on Railway (FREE)
Follow Railway backend steps from Option 1

### Frontend on Render (FREE)
1. Go to https://dashboard.render.com
2. Click **"New +"** → **"Static Site"**
3. Connect GitHub repository
4. Configure:
   ```
   Name: skope-erp-frontend
   Branch: main
   Root Directory: frontend
   Build Command: npm install && npm run build
   Publish Directory: ./dist
   ```
5. Add environment variable:
   ```
   VITE_API_URL=https://[your-railway-backend-url].up.railway.app
   ```
6. Deploy (FREE for static sites!)

---

## 🚀 OPTION 4: Fly.io (Both Services - FREE)

Fly.io offers free tier for both services!

### Step 1: Install Fly CLI
```bash
# Windows (PowerShell)
iwr https://fly.io/install.ps1 -useb | iex

# Or download from: https://fly.io/docs/hands-on/install-flyctl/
```

### Step 2: Sign Up
```bash
fly auth signup
```

### Step 3: Deploy Backend
```bash
cd backend
fly launch --name skope-erp-backend
# Follow prompts, select free tier
fly deploy
```

### Step 4: Deploy Frontend
```bash
cd frontend
fly launch --name skope-erp-frontend
# Follow prompts, select free tier
fly deploy
```

---

## 📊 Comparison Table

| Platform | Backend | Frontend | Total Cost | Ease |
|----------|---------|----------|------------|------|
| Railway + Vercel | FREE | FREE | $0 | ⭐⭐⭐⭐⭐ |
| All Railway | FREE | FREE | $0 | ⭐⭐⭐⭐ |
| Railway + Render | FREE | FREE | $0 | ⭐⭐⭐⭐ |
| Fly.io | FREE | FREE | $0 | ⭐⭐⭐ |
| Render (paid) | $7 | $7 | $14 | ⭐⭐⭐⭐⭐ |

---

## 🎯 RECOMMENDED SETUP

**Railway (Backend) + Vercel (Frontend)**

### Why?
1. ✅ **Completely FREE**
2. ✅ **Railway:** Best for Python backends
3. ✅ **Vercel:** Best for React frontends
4. ✅ **Easy setup:** 10 minutes total
5. ✅ **Auto-deploy:** Push to GitHub = auto deploy
6. ✅ **Great performance:** Both are fast
7. ✅ **No credit card:** Vercel doesn't require one

---

## 📝 Quick Setup Commands

### For Railway + Vercel:

```bash
# 1. Commit configuration files
git add railway.json backend/railway.toml frontend/railway.toml vercel.json
git commit -m "Added Railway and Vercel configurations"
git push origin main

# 2. Deploy Backend on Railway
# - Go to railway.app
# - Click "New Project" → "Deploy from GitHub"
# - Select repository
# - Add environment variables
# - Deploy

# 3. Deploy Frontend on Vercel
# - Go to vercel.com
# - Click "New Project" → Import from GitHub
# - Select repository
# - Set root directory: frontend
# - Add VITE_API_URL environment variable
# - Deploy

# Done! Both services are live and FREE!
```

---

## ✅ Success Checklist

After deployment:

- [ ] Backend deployed on Railway
- [ ] Frontend deployed on Vercel
- [ ] Backend health check passes
- [ ] Frontend loads without errors
- [ ] Can login successfully
- [ ] Dashboard shows data
- [ ] All features work
- [ ] No costs incurred

---

## 💰 Cost Breakdown

### Railway
- **Free Credit:** $5/month
- **Backend Usage:** ~$2-3/month
- **Remaining:** $2-3/month
- **Cost to You:** $0

### Vercel
- **Free Tier:** Unlimited
- **Frontend Hosting:** FREE
- **Bandwidth:** 100GB/month free
- **Cost to You:** $0

### Total Monthly Cost
**$0.00** 🎉

---

## 🔄 Auto-Deploy

Both platforms support auto-deploy:

1. Make changes locally
2. Commit and push:
   ```bash
   git add .
   git commit -m "Your changes"
   git push origin main
   ```
3. Railway auto-deploys backend
4. Vercel auto-deploys frontend
5. Wait 5 minutes
6. Changes are live!

---

## 🐛 Troubleshooting

### Railway Backend Issues

**Build Fails:**
- Check `backend/railway.toml` exists
- Verify `requirements.txt` is complete
- Check Railway logs for specific error

**Won't Start:**
- Verify environment variables are set
- Check if using `$PORT` variable
- View Railway logs

### Vercel Frontend Issues

**Build Fails:**
- Check `vercel.json` exists
- Verify `package.json` is correct
- Check Vercel build logs

**Blank Page:**
- Verify `VITE_API_URL` is correct
- Check browser console for errors
- Verify backend is accessible

---

## 📞 Support

### Railway
- **Docs:** https://docs.railway.app
- **Discord:** https://discord.gg/railway
- **Status:** https://status.railway.app

### Vercel
- **Docs:** https://vercel.com/docs
- **Discord:** https://vercel.com/discord
- **Status:** https://vercel-status.com

---

## 🎉 You're Done!

With Railway + Vercel, you get:
- ✅ **100% FREE hosting**
- ✅ **Professional infrastructure**
- ✅ **Auto-deploy on push**
- ✅ **Great performance**
- ✅ **Easy to use**
- ✅ **No credit card needed** (Vercel)

**Deploy now and enjoy your FREE application!** 🚀

---

**Status:** ✅ FREE SOLUTION READY  
**Cost:** $0/month  
**Time:** 10 minutes  
**Difficulty:** Easy

**START DEPLOYING FOR FREE!** 🆓
