# Quick Start: Deploy to Cloud (5 Minutes)

## ✅ Pre-Flight Checklist

- [ ] You have a GitHub account (https://github.com)
- [ ] Your local tool works (can run `streamlit run app.py`)
- [ ] You have these files in your project:
  - [ ] `app.py`
  - [ ] `data_processor.py`
  - [ ] `waterfall_generator.py`
  - [ ] `excel_generator.py`
  - [ ] `pdf_generator.py`
  - [ ] `requirements.txt`
  - [ ] `USAGE.md`
  - [ ] `.gitignore`

---

## 🚀 5-Minute Deployment

### 1️⃣ Create GitHub Repo (1 min)

1. Go to https://github.com/new
2. Repository name: `apd-throughput-tool`
3. Make it **Public**
4. Click **Create repository**

### 2️⃣ Upload Your Files (2 min)

1. In your new GitHub repo, click green **"Code"** button
2. Click **"Upload files"**
3. Drag and drop ALL your project files
4. Click **"Commit changes"**

### 3️⃣ Deploy to Streamlit Cloud (2 min)

1. Go to https://streamlit.io/cloud
2. Sign in with GitHub
3. Click **"New app"**
4. Select:
   - Repo: `your-username/apd-throughput-tool`
   - Branch: `main`
   - File: `app.py`
5. Click **"Deploy"**

✅ **DONE!** Your app is live!

Share this link: `https://apd-throughput-tool.streamlit.app`

---

## 📝 How to Make Updates

After making changes locally:

**Via GitHub Web:**
1. Go to your repo
2. Click "Upload files"
3. Upload changed files
4. Commit
5. Cloud updates automatically in ~1 min

**Via Git CLI (if you have it):**
```bash
git add .
git commit -m "Your changes"
git push
```

Cloud updates automatically in ~1 min!

---

## 🎯 What You'll Have

**Local** (your PC):
```bash
cd C:\Users\j0h10zh\Documents\apd-throughput-tool
venv\Scripts\activate
streamlit run app.py
```

**Cloud** (public link):
```
https://apd-throughput-tool.streamlit.app
```

Both identical, both working! 🎉

---

## 🐛 Something Not Working?

Check:
1. Is `requirements.txt` in your repo root?
2. Is `app.py` in your repo root?
3. Try refreshing the cloud link (Ctrl+Shift+R)
4. Check Streamlit Cloud dashboard for error logs

Let me know what happens! 🐶