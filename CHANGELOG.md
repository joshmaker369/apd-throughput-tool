# Changelog - APD Throughput Tool

## Version 2.0 - Flexible File Upload (Current)

### ✨ Major Improvements

#### 1. **No More Filename Requirements** 🎉
- ❌ OLD: Had to name files `powerbi.csv` and `dsd.csv`
- ✅ NEW: Upload files with ANY names!
- Auto-detection determines which file is which

#### 2. **Smart File Detection**
- Added `APDDataProcessor.detect_dataframe_type()` method
- Analyzes column names to identify PowerBI vs DSD files
- Shows which file is which in sidebar
- Falls back to manual selection if detection fails

#### 3. **DataFrame Support**
- `APDDataProcessor` now accepts:
  - File paths (old way) OR
  - Pre-loaded DataFrames (new way)
- Makes it flexible for different input sources

#### 4. **Improved UX**
- Single "Upload your data files" button (instead of 2 separate ones)
- Accept multiple files at once
- Clear feedback on which files were detected
- Better error handling

### 🔄 What Changed

**data_processor.py:**
- Updated `__init__()` to accept optional DataFrames
- Added `detect_dataframe_type()` static method
- Updated `load_data()` to handle both file paths and DataFrames
- Fixed S2APD categorization (now handles numeric values)
- Fixed Testing and Milk categorization
- Reordered category hierarchy: S2APD and Milk now come BEFORE Out of Stock

**app.py:**
- Replaced 2 file_uploader widgets with 1 multi-file uploader
- Added auto-detection logic
- Added manual fallback for ambiguous files
- Improved feedback messages

### 📊 Data Categorization Updates

**New Hierarchy:**
```
1. Uncategorized (Assortment != KEEP)
2. Manual Block (KEEP + Replen != ON)
3. Testing (KEEP + S2APD=1 + Dept in [93,94,97])
4. Active DSD (CID in DSD lookup)
5. Inactive DSD (CID in DSD lookup, not active)
6. Milk (KEEP + S2APD=1 + Dept=90)
7. S2APD (KEEP + S2APD=1 + Dept=81) ← NEW!
8. Out of Stock (KEEP + Replen ON + Picks > 0 + InStock=0)
9. Other (everything else)
```

**New Category: S2APD**
- Items with S2APD=1 and Department=81
- Shown in GREEN (addressable)
- ~52 items, ~0.95% loss

**Waterfall Updated:**
```
1. Actual TPT (gray)
2. DSD (green)
3. Other (green)
4. Milk (green)
5. S2APD (green) ← NEW!
6. Target Potential (blue)
7. Testing (yellow)
8. Out of Stock (yellow)
9. Manual Block (yellow)
```

### 🐛 Bug Fixes

1. **S2APD numeric handling**: Was comparing string '1' but column was numeric 1.0
2. **Priority ordering**: S2APD items were being caught by Out of Stock check
3. **Column name normalization**: Improved handling of variations

---

## Version 1.0 - Initial Release

- Basic waterfall chart visualization
- PowerBI and DSD data integration
- Category breakdown table
- Excel and PDF export
- Testing, Out of Stock, Manual Block, DSD, Other, Milk categories