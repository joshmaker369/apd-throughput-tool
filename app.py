"""Streamlit web dashboard for APD throughput analysis."""

import streamlit as st
from pathlib import Path
import pandas as pd
from datetime import datetime
import io
import tempfile
import os
from data_processor import APDDataProcessor
from waterfall_generator import WaterfallGenerator
from excel_generator import ExcelGenerator
from pdf_generator import PDFGenerator

# Page configuration
st.set_page_config(
    page_title="APD Throughput Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 APD Throughput Analysis Tool")
st.markdown("---")

# Sidebar for inputs
with st.sidebar:
    st.header("Configuration")
    
    # File uploads
    st.subheader("📁 Data Files")
    uploaded_files = st.file_uploader(
        "Upload your data files",
        type=['csv', 'xlsx'],
        accept_multiple_files=True,
        help="Upload PowerBI export and DSD data (any names!)"
    )
    
    # Optional metadata
    st.subheader("📋 Report Metadata (Optional)")
    store_nbr = st.number_input("Store Number", value=0, min_value=0, max_value=9999)
    analysis_date = st.date_input("Analysis Date", value=datetime.now())
    
    # Output format
    st.subheader("📄 Output Format")
    output_format = st.multiselect(
        "Select output formats",
        options=['Excel', 'PDF'],
        default=['Excel', 'PDF']
    )

# Main content area
if not uploaded_files or len(uploaded_files) < 2:
    st.info("👈 Please upload 2 files: PowerBI export and DSD data (names don't matter!)")
else:
    # Process data
    try:
        with st.spinner("Processing data..."):
            # Read uploaded files into DataFrames
            dfs = {}
            for file in uploaded_files:
                file_name = file.name.lower()
                if file_name.endswith('.csv'):
                    dfs[file.name] = pd.read_csv(file)
                else:  # xlsx
                    dfs[file.name] = pd.read_excel(file)
            
            # Auto-detect which is which
            powerbi_df = None
            dsd_df = None
            
            for file_name, df in dfs.items():
                file_type = APDDataProcessor.detect_dataframe_type(df)
                if file_type == 'powerbi':
                    powerbi_df = df
                    st.sidebar.success(f"✅ Detected PowerBI data: {file_name}")
                elif file_type == 'dsd':
                    dsd_df = df
                    st.sidebar.success(f"✅ Detected DSD data: {file_name}")
            
            # Manual fallback if detection fails
            if powerbi_df is None or dsd_df is None:
                st.sidebar.warning("⚠️ Could not auto-detect files. Using manual assignment...")
                if len(dfs) == 2:
                    file_list = list(dfs.items())
                    col1, col2 = st.sidebar.columns(2)
                    with col1:
                        powerbi_idx = st.radio(
                            "Which file is PowerBI?",
                            range(len(file_list)),
                            format_func=lambda i: file_list[i][0],
                            key="powerbi_selector"
                        )
                    with col2:
                        dsd_idx = st.radio(
                            "Which file is DSD?",
                            range(len(file_list)),
                            format_func=lambda i: file_list[i][0],
                            key="dsd_selector"
                        )
                    powerbi_df = file_list[powerbi_idx][1]
                    dsd_df = file_list[dsd_idx][1]
            
            if powerbi_df is None or dsd_df is None:
                st.error("❌ Could not identify both PowerBI and DSD files. Please check your data.")
                st.stop()
            
            # Process
            processor = APDDataProcessor(powerbi_df=powerbi_df, dsd_df=dsd_df)
            processed_df = processor.process()
            
            # Generate waterfall
            waterfall = WaterfallGenerator(processed_df)
            waterfall_fig = waterfall.generate_figure()
            breakdown_df = waterfall.generate_breakdown_table()
        
        # Display results
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📈 Waterfall Chart")
            st.plotly_chart(waterfall_fig, use_container_width=True)
        
        with col2:
            st.subheader("📊 Breakdown Summary")
            st.dataframe(breakdown_df, use_container_width=True)
        
        # Category distribution
        st.subheader("📈 Category Distribution")
        col1, col2 = st.columns(2)
        
        with col1:
            category_counts = processed_df['category'].value_counts()
            st.bar_chart(category_counts)
        
        with col2:
            category_loss = processed_df.groupby('category')['tpt loss'].sum().sort_values(ascending=False)
            st.bar_chart(category_loss)
        
        st.markdown("---")
        
        # Data table
        with st.expander("View Full Data Table", expanded=False):
            st.dataframe(processed_df, use_container_width=True)
        
        # Download outputs
        st.subheader("💾 Download Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if 'Excel' in output_format:
                # Generate Excel
                with st.spinner("Generating Excel file..."):
                    excel_path = Path(temp_dir) / "temp_output.xlsx"
                    excel_gen = ExcelGenerator(processed_df, waterfall_fig, breakdown_df)
                    excel_gen.create_workbook(str(excel_path))
                    
                    with open(excel_path, 'rb') as f:
                        excel_data = f.read()
                
                st.download_button(
                    label="📥 Download Excel",
                    data=excel_data,
                    file_name=f"APD_Analysis_{analysis_date.strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        
        with col2:
            if 'PDF' in output_format:
                # Generate PDF
                with st.spinner("Generating PDF report..."):
                    pdf_path = Path(temp_dir) / "temp_output.pdf"
                    pdf_gen = PDFGenerator(
                        processed_df,
                        waterfall_fig,
                        breakdown_df,
                        store_nbr=store_nbr if store_nbr > 0 else None,
                        analysis_date=analysis_date.strftime("%Y-%m-%d")
                    )
                    try:
                        pdf_gen.generate(str(pdf_path))
                        with open(pdf_path, 'rb') as f:
                            pdf_data = f.read()
                        
                        st.download_button(
                            label="📥 Download PDF",
                            data=pdf_data,
                            file_name=f"APD_Analysis_{analysis_date.strftime('%Y%m%d')}.pdf",
                            mime="application/pdf"
                        )
                    except Exception as e:
                        st.warning(f"PDF generation encountered an issue: {str(e)}")
        
        # Summary stats
        st.subheader("📈 Summary Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Items", len(processed_df))
        
        with col2:
            st.metric("Total TPT Loss", f"{processed_df['tpt loss'].sum():.2f}")
        
        with col3:
            st.metric("Total TPT Gain", f"{processed_df['tpt gain'].sum():.2f}")
        
        with col4:
            st.metric("Unique Categories", processed_df['category'].nunique())
        
    except Exception as e:
        st.error(f"Error processing data: {str(e)}")
        st.error("Please ensure files are in the correct format and try again.")
        import traceback
        st.text(traceback.format_exc())

st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 12px;'>
    APD Throughput Analysis Tool | Made with love for better insights
    </div>
    """,
    unsafe_allow_html=True
)