"""PDF report generation."""

import pandas as pd
from pathlib import Path
from plotly.io import to_image
import io
from datetime import datetime


class PDFGenerator:
    """Generate PDF report with summary and waterfall chart."""

    def __init__(self, processed_df: pd.DataFrame, waterfall_fig, breakdown_df: pd.DataFrame, 
                 store_nbr: int = None, analysis_date: str = None):
        """
        Initialize PDF generator.
        
        Args:
            processed_df: Processed data with categories
            waterfall_fig: Plotly waterfall figure
            breakdown_df: Breakdown table by category
            store_nbr: Store number (optional)
            analysis_date: Analysis date (optional)
        """
        self.processed_df = processed_df
        self.waterfall_fig = waterfall_fig
        self.breakdown_df = breakdown_df
        self.store_nbr = store_nbr
        self.analysis_date = analysis_date or datetime.now().strftime("%Y-%m-%d")

    def generate(self, output_path: str) -> None:
        """
        Generate PDF report.
        
        Args:
            output_path: Path to save PDF
        """
        try:
            # Ensure output directory exists
            output_path_obj = Path(output_path)
            output_path_obj.parent.mkdir(parents=True, exist_ok=True)
            
            # Convert Plotly figure to image
            print(f"Converting chart to image...")
            img_data = to_image(self.waterfall_fig, format='png', width=1200, height=700)
            img_path = output_path_obj.parent / "_temp_chart.png"
            
            print(f"Saving temporary chart image to {img_path}...")
            with open(img_path, 'wb') as f:
                f.write(img_data)
            
            # Try using reportlab for PDF generation
            try:
                from reportlab.lib.pagesizes import letter, landscape
                from reportlab.lib import colors
                from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
                from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
                from reportlab.lib.units import inch
                from reportlab.lib.enums import TA_CENTER, TA_LEFT
                
                print(f"Generating PDF with reportlab...")
                # Create PDF
                doc = SimpleDocTemplate(str(output_path), pagesize=landscape(letter))
                elements = []
                styles = getSampleStyleSheet()
                
                # Title
                title_style = ParagraphStyle(
                    'CustomTitle',
                    parent=styles['Heading1'],
                    fontSize=24,
                    textColor=colors.HexColor('#000000'),
                    spaceAfter=30,
                    alignment=TA_CENTER,
                    fontName='Helvetica-Bold'
                )
                
                title = f"APD Throughput Analysis"
                if self.store_nbr:
                    title += f" - Store {self.store_nbr}"
                if self.analysis_date:
                    title += f" - {self.analysis_date}"
                
                elements.append(Paragraph(title, title_style))
                elements.append(Spacer(1, 0.3*inch))
                
                # Add chart image
                print(f"Adding chart image to PDF...")
                img = Image(str(img_path), width=9*inch, height=5*inch)
                elements.append(img)
                elements.append(Spacer(1, 0.3*inch))
                
                # Add breakdown table
                elements.append(PageBreak())
                
                table_title_style = ParagraphStyle(
                    'TableTitle',
                    parent=styles['Heading2'],
                    fontSize=14,
                    spaceAfter=15,
                    fontName='Helvetica-Bold'
                )
                elements.append(Paragraph("Category Breakdown", table_title_style))
                elements.append(Spacer(1, 0.2*inch))
                
                # Build breakdown table
                table_data = [['Category', 'TPT Loss', 'TPT Gain', 'Item Count']]
                for _, row in self.breakdown_df.iterrows():
                    table_data.append([
                        str(row['Category']),
                        f"{row['TPT Loss']:.2f}",
                        f"{row['TPT Gain']:.2f}",
                        str(int(row['Item Count']))
                    ])
                
                table = Table(table_data, colWidths=[2*inch, 1.5*inch, 1.5*inch, 1.5*inch])
                table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D3D3D3')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F5F5')])
                ]))
                
                elements.append(table)
                
                # Build PDF
                print(f"Building PDF document...")
                doc.build(elements)
                print(f"PDF report saved to {output_path}")
                
                # Clean up temp image
                if img_path.exists():
                    img_path.unlink()
                
            except ImportError as ie:
                # Fallback: save chart image as PNG
                print(f"reportlab not available, saving as PNG instead: {ie}")
                png_path = str(output_path).replace('.pdf', '.png')
                with open(png_path, 'wb') as f:
                    f.write(img_data)
                print(f"Chart saved as PNG: {png_path}")
                    
        except Exception as e:
            print(f"Error generating PDF: {str(e)}")
            import traceback
            traceback.print_exc()
            raise