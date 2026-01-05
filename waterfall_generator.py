"""Waterfall chart generation for APD throughput analysis."""

import pandas as pd
import plotly.graph_objects as go
from typing import Dict, List, Tuple


class WaterfallGenerator:
    """Generate waterfall chart showing TPT loss breakdown."""

    # Color scheme
    COLORS = {
        'Actual TPT': '#808080',        # Gray
        'DSD': '#00B050',               # Green
        'Other': '#00B050',             # Green
        'Milk': '#00B050',              # Green
        'S2APD': '#00B050',             # Green
        'Target Potential': '#0070C0',  # Walmart Blue
        'Out of Stock': '#FFC000',      # Yellow
        'Manual Block': '#FFC000',      # Yellow
        'Testing': '#FFC000',           # Yellow
        'Uncategorized': '#FFC000',     # Yellow
    }

    def __init__(self, processed_df: pd.DataFrame):
        """
        Initialize waterfall generator.
        
        Args:
            processed_df: DataFrame with 'category' column and TPT columns
        """
        self.df = processed_df
        self.waterfall_data = None
        self.breakdown = None

    def calculate_waterfall_values(self) -> Tuple[List[str], List[float], List[str], List[str]]:
        """
        Calculate waterfall values showing addressable losses and remaining challenges.
        
        Structure:
        1. Actual TPT (gray) = Sum of tpt gain (starting point)
        2. DSD (green) = TPT Loss for DSD items (shown as relative increase)
        3. Other (green) = TPT Loss for Other items (shown as relative increase)
        4. Milk (green) = TPT Loss for Milk items (shown as relative increase)
        5. S2APD (green) = TPT Loss for S2APD items (shown as relative increase)
        6. Target Potential (walmart blue) = Checkpoint showing potential after fixing DSD/Other/Milk/S2APD
        7. Testing (yellow) = TPT Loss for Testing items (shown as relative increase)
        8. Out of Stock (yellow) = TPT Loss for OOS items (shown as relative increase)
        9. Manual Block (yellow) = TPT Loss for MB items (shown as relative increase)
        
        Returns:
            Tuple of (labels, values, colors, measure_types)
        """
        # Calculate base values - these are already in percentage format
        actual_tpt = self.df['tpt gain'].sum()
        
        # DSD breakdown (Active + Inactive)
        dsd_items = self.df[self.df['category'].str.lower().isin(['active dsd', 'inactive dsd'])]
        dsd_loss = dsd_items['tpt loss'].sum()
        
        # Other
        other_items = self.df[self.df['category'].str.lower() == 'other']
        other_loss = other_items['tpt loss'].sum()
        
        # Milk
        milk_items = self.df[self.df['category'].str.lower() == 'milk']
        milk_loss = milk_items['tpt loss'].sum()
        
        # S2APD: Assortment = KEEP AND S2APD = 1 AND Dept_Nbr = 81
        s2apd_items = self.df[self.df['category'].str.lower() == 's2apd']
        s2apd_loss = s2apd_items['tpt loss'].sum()
        
        # Target Potential = Actual TPT + (DSD + Other + Milk + S2APD losses)
        # This is the sum we show as a checkpoint
        target_potential = actual_tpt + dsd_loss + other_loss + milk_loss + s2apd_loss
        
        # Out of Stock
        oos_items = self.df[self.df['category'].str.lower() == 'out of stock']
        oos_loss = oos_items['tpt loss'].sum()
        
        # Manual Block
        mb_items = self.df[self.df['category'].str.lower() == 'manual block']
        mb_loss = mb_items['tpt loss'].sum()
        
        # Testing category
        testing_items = self.df[self.df['category'].str.lower() == 'testing']
        testing_loss = testing_items['tpt loss'].sum()
        
        # Build waterfall structure using Plotly's measure types
        # 'absolute' = starts from 0
        # 'relative' = adds to previous
        
        labels = [
            'Actual TPT',
            'DSD',
            'Other',
            'Milk',
            'S2APD',
            'Target Potential',
            'Testing',
            'Out of Stock',
            'Manual Block'
        ]
        
        # Values for each bar - shown as positive additions
        values = [
            actual_tpt,              # Actual TPT (absolute, from 0 to this value)
            dsd_loss,                # DSD (relative, added to Actual TPT)
            other_loss,              # Other (relative, added to previous)
            milk_loss,               # Milk (relative, added to previous)
            s2apd_loss,              # S2APD (relative, added to previous)
            target_potential,        # Target Potential (absolute, shown as checkpoint from 0)
            testing_loss,            # Testing (relative, shown as positive increase, yellow)
            oos_loss,                # Out of Stock (relative, shown as positive increase, yellow)
            mb_loss                  # Manual Block (relative, shown as positive increase, yellow)
        ]
        
        # Measure types for Plotly
        # 'absolute' = creates a new bar from 0 to value
        # 'relative' = creates a connector bar from previous to current
        measure = [
            'absolute',   # Actual TPT
            'relative',   # DSD
            'relative',   # Other
            'relative',   # Milk
            'relative',   # S2APD
            'absolute',   # Target Potential (checkpoint from 0)
            'relative',   # Testing
            'relative',   # Out of Stock
            'relative'    # Manual Block
        ]
        
        colors = [
            self.COLORS['Actual TPT'],
            self.COLORS['DSD'],
            self.COLORS['Other'],
            self.COLORS['Milk'],
            self.COLORS['S2APD'],
            self.COLORS['Target Potential'],
            self.COLORS['Testing'],
            self.COLORS['Out of Stock'],
            self.COLORS['Manual Block']
        ]
        
        return labels, values, colors, measure

    def generate_figure(self) -> go.Figure:
        """
        Generate Plotly waterfall chart.
        
        Returns:
            Plotly Figure object
        """
        labels, values, colors, measure = self.calculate_waterfall_values()
        
        # Create waterfall chart
        # Set colors for increasing (green), decreasing (yellow), and absolute bars (blue for Target Potential)
        fig = go.Figure(go.Waterfall(
            x=labels,
            y=values,
            measure=measure,
            connector={"line": {"color": "rgba(0,0,0,0.3)"}},
            increasing=dict(marker=dict(color=self.COLORS['DSD'])),  # Green for increasing
            decreasing=dict(marker=dict(color=self.COLORS['Out of Stock'])),  # Yellow for decreasing
            totals=dict(marker=dict(color=self.COLORS['Target Potential'])),  # Blue for absolute bars
            textposition="outside",
            texttemplate="%{y:.2f}%",
            hovertemplate="<b>%{x}</b><br>Value: %{y:.2f}%<extra></extra>"
        ))
        
        fig.update_layout(
            title="APD Throughput Waterfall Analysis",
            xaxis_title="Category",
            yaxis_title="TPT Value (%)",
            height=600,
            showlegend=False,
            template="plotly_white",
            font=dict(size=12),
            margin=dict(l=50, r=50, t=80, b=50),
            yaxis=dict(
                zeroline=True,
                gridwidth=1,
                gridcolor='lightgray'
            )
        )
        
        return fig

    def generate_breakdown_table(self) -> pd.DataFrame:
        """
        Generate breakdown table by category.
        
        Returns:
            DataFrame with category breakdown
        """
        breakdown = self.df.groupby('category').agg({
            'tpt loss': 'sum',
            'tpt gain': 'sum',
            'cid': 'count'
        }).reset_index()
        
        breakdown.columns = ['Category', 'TPT Loss', 'TPT Gain', 'Item Count']
        breakdown = breakdown.sort_values('TPT Loss', ascending=False)
        
        self.breakdown = breakdown
        return breakdown
