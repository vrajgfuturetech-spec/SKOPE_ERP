# SKOPE ERP - Complete Setup Guide

## 🚀 Quick Start (Recommended)

### Windows Users - One Command Setup

```bash
SETUP_AND_RUN.bat
```

This will:
- Install all backend dependencies
- Install all frontend dependencies
- Setup and seed the database
- Start both servers automatically

## 📋 Manual Setup (If needed)

### Prerequisites
- Python 3.8+ installed
- Node.js 16+ and npm installed
- Git (optional)

### Step 1: Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python setup_and_seed.py --reset
```

### Step 2: Frontend Setup

```bash
cd frontend
npm install
```

### Step 3: Start Servers

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## 🔐 Default Login Credentials

- **Admin User:**
  - Username: `admin@store.com`
  - Password: `admin123`

- **Manager User:**
  - Username: `manager@store.com`
  - Password: `manager123`

## 🌐 Access URLs

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs
- **Alternative API Docs:** http://localhost:8000/redoc

## ✅ Verify Installation

1. Open http://localhost:8000/health - Should return `{"status":"healthy"}`
2. Open http://localhost:8000/docs - Should show API documentation
3. Open http://localhost:3000 - Should show login page
4. Login with admin credentials
5. Navigate to Dashboard - Should show data

## 📊 Features Available

### Core Modules
- ✅ Dashboard with real-time analytics
- ✅ Inventory Management (Products, Stock, Batches)
- ✅ Sales Management (POS, Invoices)
- ✅ Customer Management (CRM, Loyalty)
- ✅ Financial Tracking (Expenses, Revenue)
- ✅ Reports & Analytics
- ✅ User Management (RBAC)
- ✅ Multi-Store Support

### Advanced Features
- ✅ Marketing Automation (Campaigns, Templates)
- ✅ Ad Integrations (Google Ads, Meta Ads)
- ✅ AI Insights & Analytics
- ✅ Advanced Analytics (12+ Chart Types)
- ✅ Live Dashboard
- ✅ WhatsApp Integration
- ✅ Email & SMS Campaigns

## 🛠️ Troubleshooting

### Backend Not Starting

**Issue:** Port 8000 already in use
```bash
# Windows - Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Issue:** Database errors
```bash
cd backend
python setup_and_seed.py --reset
```

### Frontend Not Starting

**Issue:** Port 3000 already in use
- Frontend will automatically use port 3001 or next available port

**Issue:** Module not found errors
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Cannot Login

**Issue:** Invalid credentials
```bash
cd backend
python fix_admin_user.py
```

This resets admin password to `admin123`

### API Connection Errors

**Issue:** Frontend can't connect to backend

1. Verify backend is running: http://localhost:8000/health
2. Check frontend .env file:
```bash
# frontend/.env should be empty or have:
VITE_API_URL=
```
3. Clear browser cache and reload

## 📁 Project Structure

```
SKOPE_ERP/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # All API endpoints
│   │   ├── core/            # Config, security
│   │   ├── db/              # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   └── services/        # Business logic
│   ├── setup_and_seed.py    # Database setup
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # Backend config
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── store/           # State management
│   │   └── utils/           # API client, helpers
│   ├── package.json         # Node dependencies
│   └── .env                 # Frontend config
└── SETUP_AND_RUN.bat        # One-click setup
```

## 🔧 Development Tips

### Hot Reload
Both servers support hot reload:
- Backend: Changes to Python files auto-reload
- Frontend: Changes to React files auto-reload

### Database Reset
To reset database with fresh data:
```bash
cd backend
python setup_and_seed.py --reset
```

### View Database
Use DB Browser for SQLite to view `backend/skope_erp.db`

### API Testing
Use the built-in Swagger UI at http://localhost:8000/docs

## 🚀 Deployment

### Deploy to Render

1. Push code to GitHub
2. Connect repository to Render
3. Render auto-detects `render.yaml`
4. Both services deploy automatically

See [RENDER_DEPLOYMENT_GUIDE.md](./RENDER_DEPLOYMENT_GUIDE.md) for details.

## 📞 Support

### Common Issues

1. **"Module not found" errors**
   - Run `pip install -r requirements.txt` (backend)
   - Run `npm install` (frontend)

2. **"Database locked" errors**
   - Close all connections to database
   - Restart backend server

3. **"CORS errors" in browser**
   - Verify backend is running
   - Check browser console for actual error
   - Backend allows all origins in development

4. **"Token expired" errors**
   - Logout and login again
   - Clear browser localStorage

### Getting Help

- Check API docs: http://localhost:8000/docs
- View backend logs in terminal
- Check browser console for frontend errors
- Review error messages carefully

## 🎯 Next Steps

1. ✅ Complete setup using this guide
2. ✅ Login and explore the dashboard
3. ✅ Add some products in Inventory
4. ✅ Create a test sale
5. ✅ View reports and analytics
6. ✅ Try marketing campaigns
7. ✅ Explore ad integrations

## 📝 Notes

- Default database includes sample data
- All passwords are hashed with bcrypt
- JWT tokens expire after 24 hours
- File uploads stored in `backend/uploads/`
- Frontend uses Vite for fast development

---

**Version:** 1.0.0  
**Last Updated:** February 2026  
**Status:** Production Ready ✅
