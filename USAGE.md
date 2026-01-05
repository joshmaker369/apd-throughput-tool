# APD Throughput Analysis Tool - Usage Guide

## 🚀 Quick Start

### 1. Launch the Dashboard
```bash
cd C:\Users\j0h10zh\Documents\apd-throughput-tool
venv\Scripts\activate
streamlit run app.py
```

The app will open in your browser (usually `http://localhost:8501`)

---

## 📁 Upload Your Files

**That's it!** Upload your files - names don't matter!

1. Click **"Upload your data files"** in the left sidebar
2. Select **2 files**:
   - Your PowerBI export (CSV)
   - Your DSD data (CSV or Excel)
3. The tool will **auto-detect** which is which ✅

No need to rename files to `powerbi.csv` or `dsd.csv` - just upload whatever you have!

---

## 📊 What You'll See

### Waterfall Chart
A visual breakdown showing:
- **Gray**: Actual TPT (starting point)
- **Green**: Addressable losses (DSD, Other, Milk, S2APD)
- **Blue**: Target Potential (if you fix the green items)
- **Yellow**: Remaining challenges (Testing, Out of Stock, Manual Block)

### Category Breakdown Table
Detailed stats for each category:
- Item count
- TPT gain/loss
- Category distribution

---

## 🏷️ Category Meanings

| Category | What It Is | Can Fix? |
|----------|-----------|----------|
| **DSD** | Direct Store Delivery items | ✅ Yes (vendor managed) |
| **Other** | Regular inventory items | ✅ Yes (assortment) |
| **Milk** | Dept 90, S2APD=1 (special items) | ✅ Yes |
| **S2APD** | Dept 81, S2APD=1 (special items) | ✅ Yes |
| **Testing** | Dept 93/94/97, S2APD=1 (test items) | ⚠️ Temporary |
| **Out of Stock** | Picked but inventory = 0 | ❌ Hard (supply chain) |
| **Manual Block** | Blocked from replenishment | ❌ Hard (business rule) |
| **Uncategorized** | Assortment = DELETE or other | ❌ No (being phased out) |

---

## 💡 Example Workflow

### Week 1: Initial Analysis
1. Export latest PowerBI data
2. Export latest DSD reference data
3. Upload both files to the tool
4. Review the waterfall
5. Note areas with high loss

### Week 2: Deep Dive
1. Upload new data
2. Compare waterfall to last week
3. Check if addressable losses improved
4. Focus on largest gaps

### Week 3: Validation
1. Work with team to validate categories
2. Verify DSD and Other loss numbers
3. Check S2APD and Testing classifications

---

## 🔧 File Format Requirements

### PowerBI Export Needs:
- CSV format
- Must include: `tpt gain`, `tpt loss`, `store picks`, `assortment`, `replenishment`, `s2apd`
- Can have any filename

### DSD Data Needs:
- CSV or Excel format
- Must include: `REPL_GROUP_NBR`, `dsd`, `active vendor`
- Can have any filename

---

## 🆘 Troubleshooting

**Q: "Could not identify both PowerBI and DSD files"**
- A: The tool couldn't auto-detect. Use the manual radio buttons that appear to tell it which is which

**Q: "Error processing data"**
- A: Check that both files have the required columns listed above

**Q: Numbers don't match PowerBI**
- A: This might be due to:
  - Different data export date
  - Different store selections
  - Let us know and we can investigate!

---

## 📈 Pro Tips

1. **Keep multiple versions**: Export data weekly to track trends
2. **Share the waterfall**: Screenshot the chart for meetings
3. **Focus on green**: The green bars (DSD, Other, Milk, S2APD) are actionable!
4. **Validate categories**: Spot-check items in each category for accuracy

---

## 📞 Questions or Issues?

Let me know what you find - I can improve the tool based on your feedback! 🐶