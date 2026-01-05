"""Core data processing module for APD Throughput Analysis."""

import pandas as pd
from pathlib import Path
from typing import Tuple, Dict, List


class APDDataProcessor:
    """Process PowerBI export and DSD reference data."""

    def __init__(self, powerbi_path: str = None, dsd_path: str = None, powerbi_df: pd.DataFrame = None, dsd_df: pd.DataFrame = None):
        """
        Initialize processor with either file paths or DataFrames.
        
        Args:
            powerbi_path: Path to PowerBI CSV export (optional if powerbi_df provided)
            dsd_path: Path to DSD BigQuery export (optional if dsd_df provided)
            powerbi_df: PowerBI DataFrame (optional if powerbi_path provided)
            dsd_df: DSD DataFrame (optional if dsd_path provided)
        """
        self.powerbi_path = Path(powerbi_path) if powerbi_path else None
        self.dsd_path = Path(dsd_path) if dsd_path else None
        self.powerbi_df = powerbi_df
        self.dsd_df = dsd_df
        self.processed_df = None

    @staticmethod
    def detect_dataframe_type(df: pd.DataFrame) -> str:
        """
        Auto-detect if a DataFrame is PowerBI or DSD based on columns.
        
        Args:
            df: DataFrame to analyze
            
        Returns:
            'powerbi', 'dsd', or 'unknown'
        """
        cols_lower = [c.lower().replace('_', ' ') for c in df.columns]
        cols_str = ' '.join(cols_lower)
        
        # PowerBI-specific columns
        powerbi_markers = ['tpt gain', 'tpt loss', 'store picks', 'assortment', 'replenishment']
        # DSD-specific columns
        dsd_markers = ['repl group', 'floor picked', 'mfc picked', 'active vendor', 'vendor name']
        
        powerbi_score = sum(1 for marker in powerbi_markers if marker in cols_str)
        dsd_score = sum(1 for marker in dsd_markers if marker in cols_str)
        
        if powerbi_score >= 3:
            return 'powerbi'
        elif dsd_score >= 2:
            return 'dsd'
        else:
            return 'unknown'
    
    def _normalize_column_names(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Normalize column names to handle variations.
        Makes column names case-insensitive and handles spacing.
        
        Args:
            df: DataFrame with original column names
            
        Returns:
            DataFrame with normalized column names
        """
        # Create mapping of lowercase column names to original names
        column_map = {}
        for col in df.columns:
            # Normalize: lowercase, strip whitespace, replace spaces/underscores with standard
            normalized = col.strip().lower().replace('_', ' ')
            column_map[col] = normalized
        
        # Rename columns to normalized versions
        df.columns = [column_map[col] for col in df.columns]
        return df

    def _convert_to_numeric(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Convert numeric columns to proper numeric types.
        Handles percentage strings like "4.46%" by removing % and converting to float.
        
        Args:
            df: DataFrame with potentially string numeric columns
            
        Returns:
            DataFrame with numeric columns converted
        """
        # List of columns that should be numeric
        numeric_columns = [
            'tpt loss', 'tpt gain', 'store picks', 'store picks : in stock',
            'apd picks', 's2apd', 'dept nbr', 'cid', 'repl group nbr',
            'store nbr', 'floor picked qty', 'mfc picked qty'
        ]
        
        for col in numeric_columns:
            if col in df.columns:
                # For percentage strings like "4.46%", remove % and convert
                if df[col].dtype == 'object':
                    df[col] = df[col].astype(str).str.replace('%', '', regex=False)
                # Convert to numeric, replacing non-numeric with NaN
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        return df

    def load_data(self) -> None:
        """Load PowerBI and DSD data from files or use provided DataFrames."""
        # Load PowerBI data if not already provided
        if self.powerbi_df is None:
            print(f"Loading PowerBI data from {self.powerbi_path}...")
            self.powerbi_df = pd.read_csv(self.powerbi_path)
        else:
            print("Using provided PowerBI DataFrame")
        
        # Load DSD data if not already provided
        if self.dsd_df is None:
            print(f"Loading DSD data from {self.dsd_path}...")
            if self.dsd_path.suffix.lower() in ['.xlsx', '.xls']:
                self.dsd_df = pd.read_excel(self.dsd_path)
            else:
                self.dsd_df = pd.read_csv(self.dsd_path)
        else:
            print("Using provided DSD DataFrame")
        
        # Normalize column names for both DataFrames
        self.powerbi_df = self._normalize_column_names(self.powerbi_df)
        self.dsd_df = self._normalize_column_names(self.dsd_df)
        
        # Convert numeric columns
        self.powerbi_df = self._convert_to_numeric(self.powerbi_df)
        self.dsd_df = self._convert_to_numeric(self.dsd_df)
        
        print(f"PowerBI data: {len(self.powerbi_df)} rows")
        print(f"PowerBI columns: {list(self.powerbi_df.columns)}")
        print(f"PowerBI tpt loss dtype: {self.powerbi_df['tpt loss'].dtype}")
        print(f"PowerBI tpt gain dtype: {self.powerbi_df['tpt gain'].dtype}")
        print(f"DSD data: {len(self.dsd_df)} rows")
        print(f"DSD columns: {list(self.dsd_df.columns)}")

    def _categorize_item(self, row: pd.Series, dsd_lookup: Dict) -> str:
        """
        Categorize a single item based on hierarchy.
        
        Hierarchy: Manual Block → Testing → S2APD → Active DSD → Inactive DSD → Milk → Out of Stock → Other → Blank
        
        Args:
            row: DataFrame row with item data
            dsd_lookup: Dictionary mapping CID to DSD status
            
        Returns:
            Category string
        """
        cid = row.get('cid')
        assortment = row.get('assortment')
        replenishment = row.get('replenishment')
        store_picks = row.get('store picks', 0)
        store_picks_instock = row.get('store picks : in stock', 0)  # Fixed column name
        s2apd = row.get('s2apd')
        dept_nbr = row.get('dept nbr')
        
        # Normalize strings to uppercase for consistent comparison
        assortment = str(assortment).upper() if pd.notna(assortment) else None
        replenishment = str(replenishment).upper() if pd.notna(replenishment) else None
        
        # Check if Assortment == KEEP (applies to most categories)
        if assortment != 'KEEP':
            return 'Uncategorized'
        
        # 1. Manual Block: Assortment = KEEP AND Replenishment != "Replenishment ON"
        if replenishment != 'REPLENISHMENT ON':
            return 'Manual Block'
        
        # 2. Testing: Assortment = KEEP AND S2APD = 1 AND Dept_Nbr in [93, 94, 97]
        if pd.notna(s2apd) and pd.notna(dept_nbr):
            # S2APD may be numeric 1 or string '1'
            try:
                s2apd_val = float(s2apd) if pd.notna(s2apd) else None
                if s2apd_val == 1.0 and int(dept_nbr) in [93, 94, 97]:
                    return 'Testing'
            except (ValueError, TypeError):
                pass
        
        # 3. S2APD: Assortment = KEEP AND S2APD = 1 AND Dept_Nbr = 81 (CHECK BEFORE DSD AND OOS)
        if pd.notna(s2apd) and pd.notna(dept_nbr):
            # S2APD may be numeric 1 or string '1'
            try:
                s2apd_val = float(s2apd) if pd.notna(s2apd) else None
                if s2apd_val == 1.0 and int(dept_nbr) == 81:
                    return 'S2APD'
            except (ValueError, TypeError):
                pass
        
        # 4 & 5. DSD Status (Active or Inactive)
        if pd.notna(cid):
            # Convert CID to int for lookup
            try:
                cid_int = int(cid)
                if cid_int in dsd_lookup:
                    dsd_status = dsd_lookup[cid_int]
                    if dsd_status == 'Active':
                        return 'Active DSD'
                    elif dsd_status == 'Not Active':
                        return 'Inactive DSD'
            except (ValueError, TypeError):
                pass
        
        # 6. Milk: Assortment = KEEP AND S2APD = 1 AND Dept_Nbr = 90 (CHECK BEFORE OOS)
        if pd.notna(s2apd) and pd.notna(dept_nbr):
            # S2APD may be numeric 1 or string '1'
            try:
                s2apd_val = float(s2apd) if pd.notna(s2apd) else None
                if s2apd_val == 1.0 and int(dept_nbr) == 90:
                    return 'Milk'
            except (ValueError, TypeError):
                pass
        
        # 7. Out of Stock: Assortment = KEEP AND Replenishment = "Replenishment ON" 
        #    AND Store Picks > 0 AND Store Picks Instock = 0 (CHECKED AFTER S2APD AND MILK)
        if replenishment == 'REPLENISHMENT ON':
            if (pd.notna(store_picks) and store_picks > 0) and (pd.notna(store_picks_instock) and store_picks_instock == 0):
                return 'Out of Stock'
        
        # 8. Other: Assortment = KEEP and doesn't match above
        return 'Other'

    def build_dsd_lookup(self) -> Dict[int, str]:
        """
        Build lookup dictionary mapping CID to DSD status.
        
        Returns:
            Dictionary {CID: 'Active' or 'Not Active'}
        """
        lookup = {}
        for _, row in self.dsd_df.iterrows():
            repl_group_nbr = row.get('repl group nbr')
            active_vendor = row.get('active vendor')
            
            if pd.notna(repl_group_nbr) and pd.notna(active_vendor):
                # Convert to int and map Active_vendor to DSD status
                try:
                    cid = int(repl_group_nbr)
                    dsd_status = 'Active' if active_vendor == 'Active' else 'Not Active'
                    lookup[cid] = dsd_status
                except (ValueError, TypeError):
                    continue
        
        print(f"DSD lookup built: {len(lookup)} items")
        return lookup

    def process(self) -> pd.DataFrame:
        """
        Process data: load, merge, and categorize.
        
        Returns:
            Processed DataFrame with category column
        """
        self.load_data()
        dsd_lookup = self.build_dsd_lookup()
        
        # Apply categorization
        print("Categorizing items...")
        self.processed_df = self.powerbi_df.copy()
        self.processed_df['category'] = self.processed_df.apply(
            lambda row: self._categorize_item(row, dsd_lookup), 
            axis=1
        )
        
        print(f"Categorization complete: {len(self.processed_df)} items processed")
        print(self.processed_df['category'].value_counts())
        
        return self.processed_df

    def get_summary_stats(self) -> Dict:
        """
        Calculate summary statistics by category.
        
        Returns:
            Dictionary with category breakdowns
        """
        if self.processed_df is None:
            raise ValueError("Data not processed yet. Call process() first.")
        
        # Group by category and sum TPT Loss/Gain
        summary = self.processed_df.groupby('category').agg({
            'tpt loss': 'sum',
            'tpt gain': 'sum',
            'cid': 'count'  # Item count
        }).rename(columns={'cid': 'item count'})
        
        return summary