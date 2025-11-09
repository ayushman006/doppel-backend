# 🚀 Quick Reference Card

## ⚡ Quick Start (5 Steps)

1. **Navigate to backend:**
   ```bash
   cd backend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Create .env file:**
   - Copy `env.template` to `.env`
   - Or create `.env` manually with:
     ```
     PORT=5000
     MONGODB_URI=mongodb://localhost:27017/doppelganger
     JWT_SECRET=your_secret_key_here
     NODE_ENV=development
     ```

4. **Start MongoDB:**
   - Local: Make sure MongoDB is running
   - Or use MongoDB Atlas (cloud)

5. **Start server:**
   ```bash
   npm run dev
   ```

## ✅ Verification

**Test health endpoint:**
```
http://localhost:5000/api/health
```

**Expected response:**
```json
{
  "message": "Digital Doppelgänger API is running!"
}
```

## 🧪 Quick Test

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

## 📋 File Checklist

Make sure these files exist in `backend/`:

- [ ] `server.js` - Main server file
- [ ] `package.json` - Dependencies
- [ ] `.env` - Environment variables (CREATE THIS)
- [ ] `config/database.js` - Database connection
- [ ] `middleware/auth.js` - Authentication
- [ ] `models/` - All 7 model files
- [ ] `controllers/` - All 7 controller files
- [ ] `routes/` - All 7 route files

## 🔑 Environment Variables

Required in `.env`:
```
PORT=5000
MONGODB_URI=mongodb://localhost:27017/doppelganger
JWT_SECRET=your_secret_key_here
NODE_ENV=development
```

Optional:
```
OPENAI_API_KEY=your_openai_key_here
```

## 🌐 API Endpoints

### Public (No Auth)
- `GET /api/health` - Health check
- `POST /api/auth/register` - Register
- `POST /api/auth/login` - Login

### Protected (Require Token)
All other endpoints need:
```
Authorization: Bearer <your_token>
```

**Main Endpoints:**
- `/api/tasks` - Task management
- `/api/schedules` - Schedule management
- `/api/study-sessions` - Study sessions
- `/api/activities` - Activity records
- `/api/doppelganger` - AI analysis
- `/api/chat` - AI chatbot

## 🐛 Common Issues

| Issue | Solution |
|------|----------|
| Port 5000 in use | Change `PORT=5001` in `.env` |
| MongoDB error | Start MongoDB or check connection string |
| Module not found | Run `npm install` |
| JWT error | Check `JWT_SECRET` in `.env` |

## 📚 Documentation Files

- `STEP_BY_STEP_GUIDE.md` - Complete setup guide
- `backend/README.md` - Full API documentation
- `backend/SETUP_GUIDE.md` - Detailed setup
- `backend/QUICKSTART.md` - Quick start
- `backend/FILE_STRUCTURE.md` - File structure reference

## 🎯 Next Steps

1. ✅ Backend running
2. 🔄 Connect frontend to API
3. 🔄 Update frontend API calls
4. 🔄 Store JWT tokens in frontend
5. 🔄 Test all features

---

**Need help?** Check `STEP_BY_STEP_GUIDE.md` for detailed instructions!

