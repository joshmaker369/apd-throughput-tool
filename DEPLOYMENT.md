# Deployment Guide: Streamlit Cloud

## Overview

You can now use this tool in **two ways**:

1. **Local** - Run on your PC, use with your own data
2. **Cloud** - Shared with others via web link

Both versions are identical, so you can compare results!

---

## Setup: Push to GitHub (One-Time Setup)

### Option A: GitHub Web Upload (Easiest - No Git Required)

**Step 1: Create GitHub Repository**
1. Go to https://github.com/new
2. Repository name: `apd-throughput-tool`
3. Description: "APD Throughput Analysis Tool"
4. Make it **Public** ✅
5. Click **Create repository**

**Step 2: Upload Files via Web**
1. In your new repo, click green **"Code"** button
2. Click **"Upload files"**
3. **Drag and drop** these files:
   ```
   app.py
   data_processor.py
   waterfall_generator.py
   excel_generator.py
   pdf_generator.py
   requirements.txt
   USAGE.md
   CHANGELOG.md
   .gitignore
   ```
4. Click **"Commit changes"**

✅ Done! Your code is now on GitHub!

### Option B: Git CLI (If You Know Git)

If you have Git installed:

```bash
cd C:\Users\j0h10zh\Documents\apd-throughput-tool
git init
git add .
git commit -m "Initial commit: APD Throughput Tool"
git remote add origin https://github.com/YOUR_USERNAME/apd-throughput-tool.git
git branch -M main
git push -u origin main
```

---

## Deploy to Streamlit Cloud

### Step 1: Create Streamlit Cloud Account

1. Go to https://streamlit.io/cloud
2. Click **"Sign up"**
3. Sign in with your GitHub account (the one you created the repo with)
4. Grant permissions when asked

### Step 2: Deploy Your App

1. On Streamlit Cloud dashboard, click **"New app"**
2. Fill in:
   - **GitHub repo:** `username/apd-throughput-tool`
   - **Branch:** `main`
   - **Main file path:** `app.py`
3. Click **"Deploy!"**

✅ Streamlit will build and deploy automatically!

You'll get a shareable link like:
```
https://apd-throughput-tool.streamlit.app
```

### Step 3: Share the Link

Share this link with your team! They can:
- Visit the link in any browser
- Upload their own PowerBI + DSD files
- See the waterfall analysis
- No installation needed!

---

## Using Both Local + Cloud

### Local Development (Your PC)

```bash
cd C:\Users\j0h10zh\Documents\apd-throughput-tool
venv\Scripts\activate
streamlit run app.py
```

✅ Use for testing, debugging, new features

### Cloud Version (Public)

Access at: `https://apd-throughput-tool.streamlit.app`

✅ Use for sharing with team

### Workflow

1. **Make changes locally** → Test locally
2. **Push to GitHub** → Cloud auto-updates
3. **Compare results** → Local vs Cloud

---

## Updating Your App

### After Local Changes:

**Option A: Git**
```bash
cd your\project\folder
git add .
git commit -m "Update: your changes"
git push
```

Cloud auto-updates in ~1 minute! ✅

**Option B: GitHub Web**
1. Go to your repo on GitHub
2. Click Upload files
3. Select changed files
4. Commit

Cloud auto-updates in ~1 minute! ✅

---

## Troubleshooting

**Cloud app won't load?**
- Check Streamlit Cloud dashboard for error logs
- Verify `requirements.txt` has all packages
- Check that `app.py` is in root directory

**Different results between local and cloud?**
- Make sure you're using same data files
- Cloud might take 1 min to update after git push
- Check browser cache (Ctrl+Shift+Delete)

**Want to make it private?**
- Make GitHub repo private
- Streamlit app becomes private
- Only you (and people you share link with) can access

---

## Cloud Features (Free Tier)

✅ 1 public app
✅ Shared CPU
✅ 1 GB memory
✅ Auto-HTTPS
✅ Public sharing link

### Need More?
Paid plans available on Streamlit Cloud dashboard (~$5/month)

---

## Summary

**Local:**
- Run: `streamlit run app.py`
- Good for: Development, testing, private use

**Cloud:**
- Access: `https://apd-throughput-tool.streamlit.app`
- Good for: Sharing, team access, always available

**Both synchronized** via GitHub!