# 🚀 START HERE - SKOPE ERP Quick Start

**Welcome to SKOPE ERP!** This guide will get you up and running in 5 minutes.

---

## ⚡ Super Quick Start (Recommended)

### Option 1: One-Click Setup (Windows)

Double-click this file:
```
SETUP_AND_RUN_COMPLETE.bat
```

That's it! The script will:
- ✅ Install all dependencies
- ✅ Setup database with sample data
- ✅ Start both servers
- ✅ Open the app in your browser

**Default Login:**
- Username: `admin@store.com`
- Password: `admin123`

---

## 📋 Prerequisites Check

Before running the setup, make sure you have:

1. **Python 3.8+** installed
   - Check: Open Command Prompt and type `python --version`
   - Download: https://www.python.org/downloads/

2. **Node.js 16+** installed
   - Check: Open Command Prompt and type `node --version`
   - Download: https://nodejs.org/

**Verify Installation:**
```
VERIFY_INSTALLATION.bat
```

---

## 🎯 What You Get

### Core Features
- 📦 **Inventory Management** - Track products, stock, batches
- 💰 **Sales & POS** - Complete point of sale system
- 👥 **Customer Management** - CRM with loyalty points
- 💵 **Financial Tracking** - Expenses, revenue, profit
- 📊 **Reports & Analytics** - 12+ chart types
- 👤 **User Management** - Role-based access control
- 🏪 **Multi-Store Support** - Manage multiple locations

### Advanced Features
- 📧 **Marketing Automation** - Email, SMS, WhatsApp campaigns
- 📱 **Ad Integrations** - Google Ads, Meta Ads
- 🤖 **AI Insights** - Automated recommendations
- 📈 **Live Dashboard** - Real-time analytics
- 🎨 **Modern UI** - Beautiful, responsive design

---

## 🖥️ Access URLs

Once running, access:

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

---

## 🔐 Default Users

### Admin User
- **Username:** admin@store.com
- **Password:** admin123
- **Role:** Super Admin
- **Access:** Full system access

### Manager User
- **Username:** manager@store.com
- **Password:** manager123
- **Role:** Store Manager
- **Access:** Store operations

---

## 📱 Quick Tour

After logging in:

1. **Dashboard** - Overview of sales, revenue, top products
2. **Inventory** - Add/edit products, manage stock
3. **Sales** - Create new sales, view history
4. **Customers** - Manage customer database
5. **Financial** - Track expenses and revenue
6. **Marketing** - Create campaigns, view analytics
7. **Reports** - Generate detailed reports
8. **Analytics** - View advanced charts and insights

---

## 🛠️ Manual Setup (If Needed)

### Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python setup_and_seed.py --reset
python -m uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

---

## 🔧 Troubleshooting

### Backend Won't Start

**Problem:** Port 8000 already in use
```bash
# Find and kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Problem:** Database errors
```bash
cd backend
python setup_and_seed.py --reset
```

### Frontend Won't Start

**Problem:** Module errors
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Can't Login

**Problem:** Invalid credentials
```bash
cd backend
python fix_admin_user.py
```

### Connection Errors

1. Verify backend is running: http://localhost:8000/health
2. Check browser console for errors
3. Clear browser cache
4. Restart both servers

---

## 📚 Documentation

- **[COMPLETE_SETUP_GUIDE.md](./COMPLETE_SETUP_GUIDE.md)** - Detailed setup instructions
- **[PROJECT_STATUS.md](./PROJECT_STATUS.md)** - Complete feature list
- **[TROUBLESHOOTING.md](./TROUBLESHOOTING.md)** - Common issues and fixes
- **[API_DOCUMENTATION.md](./API_DOCUMENTATION.md)** - API reference

---

## 🧪 Test Your Installation

Run this to verify everything is working:
```
TEST_SYSTEM.bat
```

---

## 📊 Sample Data Included

The database comes pre-loaded with:
- ✅ 2 users (admin, manager)
- ✅ 1 store
- ✅ 50+ products
- ✅ 100+ sales records
- ✅ 50+ customers
- ✅ Sample campaigns
- ✅ Sample expenses

You can start using the system immediately!

---

## 🎨 UI Features

- 🌙 Dark theme optimized
- 📱 Fully responsive
- ⚡ Fast and smooth
- 🎯 Intuitive navigation
- 📊 Interactive charts
- 🔔 Toast notifications
- ✨ Smooth animations

---

## 🚀 Next Steps

1. ✅ Run `SETUP_AND_RUN_COMPLETE.bat`
2. ✅ Login with admin credentials
3. ✅ Explore the dashboard
4. ✅ Add a product in Inventory
5. ✅ Create a test sale
6. ✅ View reports and analytics
7. ✅ Try marketing features

---

## 💡 Pro Tips

- Use **Ctrl+K** for quick search (coming soon)
- Check **API Docs** at http://localhost:8000/docs
- View **Live Dashboard** for real-time updates
- Explore **Analytics** page for 12+ chart types
- Try **Marketing Automation** for campaigns

---

## 🆘 Need Help?

1. Check [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)
2. View API docs at http://localhost:8000/docs
3. Check browser console for errors
4. Review backend terminal for logs

---

## 📞 Quick Commands

### Start Backend Only
```
START_BACKEND.bat
```

### Start Frontend Only
```
START_FRONTEND.bat
```

### Start Both Servers
```
START_BOTH_SERVERS.bat
```

### Reset Database
```bash
cd backend
python setup_and_seed.py --reset
```

### Test System
```
TEST_SYSTEM.bat
```

---

## ✅ System Requirements

### Minimum
- Windows 10/11
- Python 3.8+
- Node.js 16+
- 4GB RAM
- 2GB free disk space

### Recommended
- Windows 11
- Python 3.11+
- Node.js 18+
- 8GB RAM
- 5GB free disk space
- SSD for better performance

---

## 🎯 Ready to Start?

1. **Verify prerequisites** - Run `VERIFY_INSTALLATION.bat`
2. **Setup and run** - Run `SETUP_AND_RUN_COMPLETE.bat`
3. **Login** - Use `admin@store.com` / `admin123`
4. **Explore** - Check out all the features!

---

## 🌟 Features Highlights

### What Makes SKOPE ERP Special?

✨ **All-in-One Solution**
- Everything you need for retail management
- No need for multiple tools

🚀 **Easy to Use**
- Intuitive interface
- Quick setup
- Sample data included

💪 **Powerful Features**
- Advanced analytics
- Marketing automation
- AI insights

🎨 **Beautiful Design**
- Modern UI
- Smooth animations
- Responsive layout

🔒 **Secure**
- JWT authentication
- Role-based access
- Encrypted passwords

📈 **Scalable**
- Multi-store support
- Handles large datasets
- Production ready

---

## 🎉 You're All Set!

Everything is configured and ready to use. Just run the setup script and start exploring!

**Happy Managing! 🚀**

---

**Version:** 1.0.0  
**Status:** ✅ Production Ready  
**Last Updated:** February 23, 2026
