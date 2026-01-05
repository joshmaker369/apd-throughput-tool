# 📊 APD Throughput Analysis Tool

**Your smart waterfall visualization for APD throughput analysis - now with local AND cloud deployment!**

---

## 🎯 What This Does

Analyzes your PowerBI data + DSD reference data to create a **throughput waterfall** showing:

```
Actual TPT (44.6%)
├─ Green bars: Addressable losses (can be fixed!)
│  ├─ DSD: 4.1%
│  ├─ Other: 3.3%
│  ├─ S2APD: 0.95%  ← New category
│  └─ Milk: 0.0%
├─ Blue bar: Target Potential (73.1% if you fix above)
└─ Yellow bars: Remaining challenges (harder to fix)
   ├─ Testing: 1.6%
   ├─ Out of Stock: 6.9%
   └─ Manual Block: 4.5%
```

**Smart auto-categorization** of 9k+ items into actionable buckets!

---

## 🚀 Quick Start (Choose Your Path)

### Option 1: Use Locally (On Your PC)

```bash
cd C:\Users\j0h10zh\Documents\apd-throughput-tool
venv\Scripts\activate
streamlit run app.py
```

Then:
1. Upload your PowerBI export (CSV)
2. Upload your DSD data (CSV/Excel)
3. Get instant waterfall analysis!

👤 **Good for:** Personal testing, development, private analysis

### Option 2: Deploy to Cloud (Public Link)

**See:** [QUICK_START_CLOUD.md](QUICK_START_CLOUD.md) (5 min setup)

1. Create GitHub repo
2. Upload your files
3. Deploy to Streamlit Cloud
4. Get public link: `https://apd-throughput-tool.streamlit.app`

👥 **Good for:** Sharing with team, always available, no installation needed

---

## 📁 File Upload

Just upload 2 files - **names don't matter!**

✅ The tool auto-detects which is which

| File | What It Needs |
|------|---------------|
| **PowerBI Export** | Columns: `tpt gain`, `tpt loss`, `store picks`, `assortment`, `replenishment`, `s2apd` |
| **DSD Data** | Columns: `REPL_GROUP_NBR`, `dsd`, `active vendor` |

---

## 🏷️ Categories Explained

| Category | Type | Items | Fixable? |
|----------|------|-------|----------|
| **DSD** | Addressable | Direct store delivery items | ✅ Yes |
| **Other** | Addressable | Regular assortment items | ✅ Yes |
| **Milk** | Addressable | Dept 90 special items | ✅ Yes |
| **S2APD** | Addressable | Dept 81 special items | ✅ Yes |
| **Testing** | Challenging | Dept 93/94/97 test items | ⚠️ Temporary |
| **Out of Stock** | Challenging | Picked but not in inventory | ❌ Hard |
| **Manual Block** | Challenging | Blocked from replenishment | ❌ Hard |
| **Uncategorized** | Non-addressable | Being phased out | ❌ No |

---

## 💡 Features

✅ **Smart File Detection** - Upload with any filename  
✅ **Instant Waterfall** - Visual throughput breakdown  
✅ **Category Breakdown** - Detailed stats per category  
✅ **Auto-Categorization** - Intelligent item bucketing  
✅ **Comparison Ready** - Use local + cloud to compare  
✅ **Mobile Friendly** - Works on phone/tablet  

---

## 📖 Documentation

- **[USAGE.md](USAGE.md)** - How to use the tool
- **[QUICK_START_CLOUD.md](QUICK_START_CLOUD.md)** - 5-min cloud deployment
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Full deployment guide
- **[CHANGELOG.md](CHANGELOG.md)** - What's new

---

## 🔄 Local + Cloud Workflow

```
Your PC (Local)                 Cloud (Public)
│                               │
├─ Run: streamlit run app.py    ├─ Share link with team
├─ Test new features             ├─ No installation needed
├─ Edit code locally             ├─ Always available
└─ Push to GitHub → Cloud auto-updates!
```

**Why both?**
- Develop locally, fast iteration
- Share via cloud, easy collaboration
- Compare results between versions
- GitHub keeps everything in sync

---

## 🐛 Troubleshooting

**"Error processing data"**
→ Check that files have required columns (see above)

**Numbers different from PowerBI?**
→ Check you're using same data export and store filters

**Cloud app won't load?**
→ Check [Streamlit Cloud dashboard](https://share.streamlit.io) for error logs

---

## 📊 Technology Stack

- **Frontend:** Streamlit (Python web framework)
- **Data:** Pandas (CSV/Excel processing)
- **Viz:** Plotly (interactive waterfall)
- **Export:** OpenPyXL (Excel), ReportLab (PDF)

---

## 🎓 Next Steps

1. **Try locally:** `streamlit run app.py`
2. **Validate results:** Compare to PowerBI
3. **Deploy to cloud:** See [QUICK_START_CLOUD.md](QUICK_START_CLOUD.md)
4. **Share link:** Team can access anytime
5. **Iterate:** Make improvements, push to GitHub

---

## 📝 Notes

- S2APD category is **NEW** - Department 81 items with S2APD=1
- Testing category for experimental stores (Depts 93, 94, 97)
- All numbers auto-calculated from source data
- No sensitive data stored - you control uploads

---

## 🐶 Questions?

I'm here to help! Let me know:
- What works/doesn't work
- What features you'd like
- Questions about results
- Issues with deployment

**Happy analyzing!** 📈