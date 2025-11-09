# 🚀 Complete Step-by-Step Setup Guide

## 📋 Prerequisites

Before you start, ensure you have:
- ✅ **Node.js** installed (v14 or higher) - [Download here](https://nodejs.org/)
- ✅ **npm** (comes with Node.js) - Check with: `npm --version`
- ✅ **MongoDB** installed and running OR MongoDB Atlas account

## 📁 Verify File Structure

Your project should have this structure:

```
doppel-demo-main/
├── backend/                          # ✅ Backend folder (NEW)
│   ├── config/
│   │   └── database.js              # ✅ Database connection
│   ├── controllers/                 # ✅ All controllers
│   │   ├── activityController.js
│   │   ├── authController.js
│   │   ├── chatController.js
│   │   ├── doppelgangerController.js
│   │   ├── scheduleController.js
│   │   ├── studySessionController.js
│   │   └── taskController.js
│   ├── middleware/
│   │   └── auth.js                  # ✅ Authentication middleware
│   ├── models/                      # ✅ MongoDB models
│   │   ├── Activity.js
│   │   ├── Chat.js
│   │   ├── DoppelgangerAnalysis.js
│   │   ├── Schedule.js
│   │   ├── StudySession.js
│   │   ├── Task.js
│   │   └── User.js
│   ├── routes/                      # ✅ API routes
│   │   ├── activityRoutes.js
│   │   ├── authRoutes.js
│   │   ├── chatRoutes.js
│   │   ├── doppelgangerRoutes.js
│   │   ├── scheduleRoutes.js
│   │   ├── studySessionRoutes.js
│   │   └── taskRoutes.js
│   ├── .env                         # ⚠️ CREATE THIS FILE
│   ├── .gitignore                   # ✅ Git ignore file
│   ├── env.template                 # ✅ Template for .env
│   ├── package.json                 # ✅ Dependencies
│   ├── server.js                    # ✅ Main server file
│   ├── test-api.ps1                 # ✅ Test script (Windows)
│   ├── test-api.sh                  # ✅ Test script (Linux/Mac)
│   ├── SETUP_GUIDE.md               # ✅ Detailed setup guide
│   └── README.md                    # ✅ API documentation
└── src/                             # ✅ Frontend (existing)
    └── ...
```

## 🔧 Step-by-Step Setup

### **STEP 1: Open Terminal/Command Prompt**

- **Windows:** Press `Win + R`, type `cmd` or `powershell`, press Enter
- **Mac/Linux:** Open Terminal

### **STEP 2: Navigate to Backend Directory**

```bash
cd path/to/doppel-demo-main/backend
```

**Example:**
```bash
cd C:\Users\user\Downloads\doppel-demo-main\doppel-demo-main\backend
```

### **STEP 3: Install Dependencies**

```bash
npm install
```

**Expected output:**
```
added 150 packages, and audited 151 packages in 5s
```

**If you see errors:**
- Make sure you're in the `backend` directory
- Try: `npm cache clean --force` then `npm install` again
- Check Node.js version: `node --version` (should be v14+)

### **STEP 4: Create .env File**

#### **Option A: Windows (Command Prompt)**
```cmd
cd backend
type nul > .env
notepad .env
```

#### **Option B: Windows (PowerShell)**
```powershell
cd backend
New-Item -Path .env -ItemType File
notepad .env
```

#### **Option C: Mac/Linux**
```bash
cd backend
touch .env
nano .env
```

#### **Option D: Manual Creation**
1. Open the `backend` folder in your file explorer
2. Create a new file named `.env` (with the dot at the beginning)
3. Open it with any text editor

### **STEP 5: Add Content to .env File**

Copy and paste this into your `.env` file:

```env
PORT=5000
MONGODB_URI=mongodb://localhost:27017/doppelganger
JWT_SECRET=my_super_secret_jwt_key_12345_change_this_in_production
NODE_ENV=development

# Optional: For AI Chatbot (OpenAI API)
# OPENAI_API_KEY=your_openai_api_key_here
```

**Important Notes:**
- Replace `my_super_secret_jwt_key_12345_change_this_in_production` with a strong random string
- If using MongoDB Atlas, replace `MONGODB_URI` with your connection string
- Save the file

### **STEP 6: Start MongoDB**

#### **Option A: Local MongoDB (Windows)**

1. **Check if MongoDB is installed:**
   ```cmd
   mongod --version
   ```

2. **Start MongoDB:**
   - If installed as a service, it should start automatically
   - Or manually: Open Services (Win + R, type `services.msc`), find "MongoDB", right-click → Start
   - Or via command: `net start MongoDB`

3. **Verify MongoDB is running:**
   ```cmd
   mongosh
   ```
   If you see the MongoDB shell, type `exit` to leave.

#### **Option B: Local MongoDB (Mac/Linux)**

```bash
# Start MongoDB
brew services start mongodb-community
# or
sudo systemctl start mongod

# Verify
mongosh
```

#### **Option C: MongoDB Atlas (Cloud - Recommended for Beginners)**

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register)
2. Create a free account
3. Create a free cluster (M0)
4. Click "Connect" → "Connect your application"
5. Copy the connection string
6. Replace `<password>` with your database password
7. Update `.env` file:
   ```
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/doppelganger
   ```

### **STEP 7: Start the Backend Server**

In the `backend` directory, run:

```bash
npm run dev
```

**Expected output:**
```
Server is running on port 5000
Environment: development
MongoDB Connected: localhost:27017
```

**✅ If you see this, your server is running!**

**❌ If you see errors:**

| Error | Solution |
|-------|----------|
| `MongoDB connection error` | Make sure MongoDB is running (Step 6) |
| `Port 5000 already in use` | Change `PORT=5001` in `.env` file |
| `Cannot find module` | Run `npm install` again |
| `JWT_SECRET is required` | Check your `.env` file has `JWT_SECRET` |

**Keep this terminal window open!** The server needs to keep running.

### **STEP 8: Test the API**

Open a **NEW terminal window** (keep the server running in the first one).

#### **Test 1: Health Check**

**Windows (PowerShell):**
```powershell
Invoke-RestMethod -Uri http://localhost:5000/api/health
```

**Windows (Command Prompt) or Mac/Linux:**
```bash
curl http://localhost:5000/api/health
```

**Or open in browser:**
```
http://localhost:5000/api/health
```

**Expected response:**
```json
{
  "message": "Digital Doppelgänger API is running!"
}
```

#### **Test 2: Register a User**

**Windows (PowerShell):**
```powershell
$body = @{
    email = "test@example.com"
    password = "password123"
    avatar = @{
        color = "#8b5cf6"
        nickname = "Test User"
    }
} | ConvertTo-Json

Invoke-RestMethod -Uri http://localhost:5000/api/auth/register -Method POST -Body $body -ContentType "application/json"
```

**Windows (Command Prompt) or Mac/Linux:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"test@example.com\",\"password\":\"password123\",\"avatar\":{\"color\":\"#8b5cf6\",\"nickname\":\"Test User\"}}"
```

**Expected response:**
```json
{
  "message": "User created successfully",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "...",
    "email": "test@example.com",
    "avatar": {
      "color": "#8b5cf6",
      "nickname": "Test User"
    }
  }
}
```

**✅ Save the `token` from the response!** You'll need it for authenticated requests.

#### **Test 3: Run Automated Test Script**

**Windows (PowerShell):**
```powershell
cd backend
.\test-api.ps1
```

**Mac/Linux:**
```bash
cd backend
chmod +x test-api.sh
./test-api.sh
```

This will test all endpoints automatically!

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Dependencies installed (`node_modules` folder exists in `backend`)
- [ ] `.env` file created with correct values
- [ ] MongoDB is running
- [ ] Server starts without errors
- [ ] Health endpoint returns success
- [ ] Can register a new user
- [ ] Can login with credentials
- [ ] Can create a task (with token)
- [ ] Can get tasks (with token)

## 🧪 Manual Testing Guide

### Test Authentication Endpoints

1. **Register:** `POST /api/auth/register`
2. **Login:** `POST /api/auth/login`
3. **Get Profile:** `GET /api/auth/profile` (requires token)
4. **Update Avatar:** `PUT /api/auth/avatar` (requires token)

### Test Task Endpoints

1. **Create Task:** `POST /api/tasks` (requires token)
2. **Get Tasks:** `GET /api/tasks` (requires token)
3. **Update Task:** `PUT /api/tasks/:id` (requires token)
4. **Delete Task:** `DELETE /api/tasks/:id` (requires token)

### Test Other Endpoints

- **Schedules:** `/api/schedules`
- **Study Sessions:** `/api/study-sessions`
- **Activities:** `/api/activities`
- **Doppelgänger:** `/api/doppelganger`
- **Chat:** `/api/chat`

## 🔗 Connecting Frontend to Backend

Once the backend is working, update your frontend to use the API:

1. **Update API base URL** in your frontend code:
   ```javascript
   const API_BASE_URL = 'http://localhost:5000/api';
   ```

2. **Store JWT token** after login:
   ```javascript
   localStorage.setItem('token', response.token);
   ```

3. **Include token in requests:**
   ```javascript
   headers: {
     'Authorization': `Bearer ${localStorage.getItem('token')}`
   }
   ```

## 🐛 Common Issues & Solutions

### Issue 1: "Cannot find module"
**Solution:**
```bash
cd backend
rm -rf node_modules package-lock.json  # Mac/Linux
# or
rmdir /s node_modules package-lock.json  # Windows
npm install
```

### Issue 2: "MongoDB connection error"
**Solutions:**
1. Make sure MongoDB is running
2. Check your `MONGODB_URI` in `.env` file
3. For MongoDB Atlas, check your IP whitelist

### Issue 3: "Port 5000 already in use"
**Solution:** Change `PORT=5001` in `.env` file

### Issue 4: "EADDRINUSE: address already in use"
**Solution:**
- Find and stop the process using the port
- Or change the port in `.env` file

### Issue 5: PowerShell execution policy error
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📝 Next Steps

1. ✅ Backend is running and tested
2. 🔄 Connect your frontend to the backend API
3. 🔄 Update frontend API calls to use `http://localhost:5000/api/...`
4. 🔄 Store JWT tokens in frontend (localStorage or state)
5. 🔄 Test all features end-to-end

## 🎯 Quick Reference

**Start Server:**
```bash
cd backend
npm run dev
```

**Stop Server:**
Press `Ctrl + C` in the terminal where server is running

**Test API:**
```bash
# Windows
.\test-api.ps1

# Mac/Linux
./test-api.sh
```

**Health Check:**
```
http://localhost:5000/api/health
```

## 📚 Additional Resources

- **Backend README:** `backend/README.md` - Full API documentation
- **Quick Start:** `backend/QUICKSTART.md` - Quick setup guide
- **Setup Guide:** `backend/SETUP_GUIDE.md` - Detailed setup instructions

---

**🎉 Congratulations!** Your backend is now set up and ready to use!

