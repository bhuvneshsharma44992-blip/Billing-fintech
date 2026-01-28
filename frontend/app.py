# Streamlit frontend for FinTech Billing & GST Analytics
# Keep UI simple and business-focused for MBA audience
import sys
import os
from pathlib import Path

# Ensure backend package is importable when running from project root
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px
from backend.billing import generate_invoice
from backend.database import engine

def generate_html_invoice(invoice_data):
    """Generate a professional HTML invoice (print-friendly)."""
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                background: white;
            }}
            .invoice-container {{
                border: 2px solid #667eea;
                padding: 30px;
                border-radius: 10px;
            }}
            .invoice-header {{
                text-align: center;
                margin-bottom: 30px;
                border-bottom: 3px solid #667eea;
                padding-bottom: 20px;
            }}
            .invoice-header h1 {{
                color: #667eea;
                margin: 0;
                font-size: 32px;
            }}
            .invoice-id {{
                color: #666;
                font-size: 14px;
                margin-top: 10px;
            }}
            .section {{
                margin: 20px 0;
            }}
            .section-title {{
                background: #667eea;
                color: white;
                padding: 10px 15px;
                border-radius: 5px;
                margin-bottom: 15px;
                font-weight: bold;
            }}
            .details-row {{
                display: flex;
                justify-content: space-between;
                padding: 8px 0;
                border-bottom: 1px solid #eee;
            }}
            .details-label {{
                font-weight: bold;
                color: #333;
            }}
            .details-value {{
                color: #666;
            }}
            .amount-table {{
                width: 100%;
                border-collapse: collapse;
                margin: 15px 0;
            }}
            .amount-table th {{
                background: #f0f0f0;
                padding: 10px;
                text-align: left;
                border-bottom: 2px solid #667eea;
            }}
            .amount-table td {{
                padding: 12px 10px;
                border-bottom: 1px solid #eee;
            }}
            .amount-table tr:last-child td {{
                border-bottom: 2px solid #667eea;
            }}
            .total-row {{
                background: #f0f0f0;
                font-weight: bold;
                font-size: 16px;
            }}
            .total-payable {{
                background: #667eea;
                color: white;
                font-weight: bold;
                font-size: 18px;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid #eee;
                color: #999;
                font-size: 12px;
            }}
            @media print {{
                body {{ margin: 0; padding: 0; }}
                .invoice-container {{ border: none; box-shadow: none; }}
            }}
        </style>
    </head>
    <body>
        <div class="invoice-container">
            <div class="invoice-header">
                <h1>INVOICE</h1>
                <div class="invoice-id">Invoice ID: <strong>{invoice_data['invoice_id']}</strong></div>
                <div class="invoice-id">Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
            </div>
            
            <div class="section">
                <div class="section-title">Invoice Details</div>
                <div class="details-row">
                    <span class="details-label">Product:</span>
                    <span class="details-value">{invoice_data['product_name']}</span>
                </div>
                <div class="details-row">
                    <span class="details-label">Category:</span>
                    <span class="details-value">{invoice_data['category']}</span>
                </div>
                <div class="details-row">
                    <span class="details-label">Buyer State:</span>
                    <span class="details-value">{invoice_data.get('buyer_state', 'N/A')}</span>
                </div>
                <div class="details-row">
                    <span class="details-label">Seller State:</span>
                    <span class="details-value">{invoice_data.get('seller_state', 'N/A')}</span>
                </div>
            </div>
            
            <div class="section">
                <div class="section-title">Amount Breakdown</div>
                <table class="amount-table">
                    <thead>
                        <tr>
                            <th>Description</th>
                            <th style="text-align: right;">Amount (Rs.)</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Base Price</strong></td>
                            <td style="text-align: right;"><strong>{invoice_data['base_price']:,.2f}</strong></td>
                        </tr>
    """
    
    if invoice_data['cgst'] > 0:
        html += f"""
                        <tr>
                            <td>CGST (Central GST @ {invoice_data['gst_rate']/2}%)</td>
                            <td style="text-align: right;">{invoice_data['cgst']:,.2f}</td>
                        </tr>
        """
    if invoice_data['sgst'] > 0:
        html += f"""
                        <tr>
                            <td>SGST (State GST @ {invoice_data['gst_rate']/2}%)</td>
                            <td style="text-align: right;">{invoice_data['sgst']:,.2f}</td>
                        </tr>
        """
    if invoice_data['igst'] > 0:
        html += f"""
                        <tr>
                            <td>IGST (Integrated GST @ {invoice_data['gst_rate']}%)</td>
                            <td style="text-align: right;">{invoice_data['igst']:,.2f}</td>
                        </tr>
        """
    
    html += f"""
                        <tr class="total-row">
                            <td>Total GST</td>
                            <td style="text-align: right;">{invoice_data['total_gst']:,.2f}</td>
                        </tr>
                        <tr class="total-payable">
                            <td>TOTAL PAYABLE</td>
                            <td style="text-align: right;">Rs. {invoice_data['total_amount']:,.2f}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            
            <div class="footer">
                <p>This is an electronically generated invoice. No signature required.</p>
                <p>For any queries, please contact support.</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html
    pdf.ln(3)
    pdf.cell(0, 0, "", border=1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    # Amount Breakdown
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "AMOUNT BREAKDOWN", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(80, 6, "Base Price")
    pdf.cell(0, 6, f"Rs. {invoice_data['base_price']:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
    
    # GST Details
    pdf.set_font("Helvetica", "", 9)
    if invoice_data['cgst'] > 0:
        pdf.cell(80, 5, "CGST (Central)")
        pdf.cell(0, 5, f"Rs. {invoice_data['cgst']:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
    if invoice_data['sgst'] > 0:
        pdf.cell(80, 5, "SGST (State)")
        pdf.cell(0, 5, f"Rs. {invoice_data['sgst']:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
    if invoice_data['igst'] > 0:
        pdf.cell(80, 5, "IGST (Integrated)")
        pdf.cell(0, 5, f"Rs. {invoice_data['igst']:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
    
    pdf.cell(80, 5, "Total GST")
    pdf.cell(0, 5, f"Rs. {invoice_data['total_gst']:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
    
    # Separator
    pdf.ln(2)
    pdf.cell(0, 0, "", border=1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    # Total Amount
    pdf.ln(3)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(80, 8, "TOTAL PAYABLE")
    pdf.cell(0, 8, f"Rs. {invoice_data['total_amount']:,.2f}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R", border=1)
    
    # Footer
    pdf.ln(8)
    pdf.set_font("Helvetica", "I", 8)
    pdf.cell(0, 5, "This is an electronically generated invoice.", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    
    return bytes(pdf.output())

st.set_page_config(page_title="FinTech Billing & GST", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for better styling
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .invoice-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 10px;
        color: white;
        margin-bottom: 20px;
    }
    .success-badge {
        background-color: #10b981;
        color: white;
        padding: 10px 20px;
        border-radius: 5px;
        display: inline-block;
        margin: 10px 0;
    }
    .section-title {
        color: #667eea;
        font-size: 24px;
        font-weight: bold;
        margin-top: 30px;
        margin-bottom: 15px;
        border-bottom: 3px solid #667eea;
        padding-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("💰 FinTech Billing & GST Analytics System")
st.markdown("""
<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; border-radius: 10px; color: white; margin-bottom: 30px;">
    <h3>📊 Intelligent GST Automation for Modern Businesses</h3>
    <p>Automatically calculate GST, generate professional invoices, and gain business insights from your billing data.</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state for invoice
if "current_invoice" not in st.session_state:
    st.session_state.current_invoice = None

# --- Input form ---
st.markdown('<h2 class="section-title">📝 Invoice Generator</h2>', unsafe_allow_html=True)

with st.form("invoice_form", border=True):
    col1, col2 = st.columns(2)
    with col1:
        product_name = st.text_input("📦 Product Name", "Premium Subscription")
        category = st.selectbox("🏷️ Category", ["financial_service", "electronics", "food", "books", "clothing", "luxury"]) 
        base_price = st.number_input("💵 Base Price (Rs.)", min_value=0.0, value=1000.0, format="%.2f")
    with col2:
        buyer_state = st.text_input("🏛️ Buyer State", "Karnataka")
        seller_state = st.text_input("🏭 Seller State", "Karnataka")
        col_submit = st.columns([1, 3])
        with col_submit[0]:
            submitted = st.form_submit_button("✨ Generate Invoice", use_container_width=True)

    if submitted:
        invoice = generate_invoice(product_name, category, float(base_price), buyer_state, seller_state)
        st.session_state.current_invoice = invoice

# Display invoice and download button OUTSIDE form
if st.session_state.current_invoice:
    invoice = st.session_state.current_invoice
    
    # Success message
    st.markdown(f"""
    <div class="success-badge" style="font-size: 16px;">
        ✅ Invoice Created Successfully - ID: {invoice['invoice_id']}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<h3 class="section-title">💎 Invoice Summary</h3>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Base Price", f"₹{invoice['base_price']:,.2f}")
    col2.metric("📊 Total GST", f"₹{invoice['total_gst']:,.2f}")
    col3.metric("💳 Total Payable", f"₹{invoice['total_amount']:,.2f}")
    
    # Action Buttons
    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("🖨️ View & Print Invoice", use_container_width=True):
            st.session_state.show_invoice = True
    with btn_col2:
        if st.button("🔄 Create New Invoice", use_container_width=True):
            st.session_state.current_invoice = None
            st.session_state.show_invoice = False
            st.rerun()
    
    # Display print-friendly invoice modal
    if st.session_state.get("show_invoice", False):
        st.markdown('<h3 class="section-title">📄 Invoice Details (Print-Friendly)</h3>', unsafe_allow_html=True)
        html_invoice = generate_html_invoice(invoice)
        st.components.v1.html(html_invoice, height=900, scrolling=True)
        st.info("💡 Tip: Use Ctrl+P (or Cmd+P on Mac) to print or save as PDF from your browser")
    
    # Display detailed breakdown
    st.markdown('<h3 class="section-title">📋 Tax Breakdown</h3>', unsafe_allow_html=True)
    breakdown = pd.DataFrame({
        "Tax Type": ["CGST", "SGST", "IGST"],
        "Amount (₹)": [invoice["cgst"], invoice["sgst"], invoice["igst"]]
    })
    st.table(breakdown[breakdown["Amount (₹)"] > 0])

    # GST Breakup Chart
    st.markdown('<h3 class="section-title">📈 GST Breakup</h3>', unsafe_allow_html=True)
    gst_df = pd.DataFrame([{
        "Type": "CGST",
        "Amount": invoice["cgst"]
    },{
        "Type": "SGST",
        "Amount": invoice["sgst"]
    },{
        "Type": "IGST",
        "Amount": invoice["igst"]
    }])
    gst_df = gst_df[gst_df["Amount"] > 0]  # Only show applicable taxes
    if not gst_df.empty:
        fig = px.pie(gst_df, names="Type", values="Amount", title="GST Tax Distribution")
        fig.update_layout(height=400, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)

# --- Dashboard ---
st.markdown('<h2 class="section-title">📊 Management Dashboard</h2>', unsafe_allow_html=True)

@st.cache_data(ttl=5)
def load_invoices():
    df = pd.read_sql_table('invoices', con=engine)
    df['created_at'] = pd.to_datetime(df['created_at'])
    df['month'] = df['created_at'].dt.to_period('M').astype(str)
    return df

invoices = load_invoices()

if len(invoices) > 0:
    # Key metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Total Revenue", f"₹{invoices['total_amount'].sum():,.2f}")
    col2.metric("📊 Total GST Collected", f"₹{invoices['total_gst'].sum():,.2f}")
    col3.metric("📄 Total Invoices", f"{len(invoices)}")

    # Analytics section
    st.markdown('<h3 class="section-title">📈 Sales Analytics</h3>', unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["📦 Products", "💹 Revenue", "📅 Monthly", "📋 Data"])
    
    with tab1:
        prod = invoices.groupby('product_name').agg({'total_amount':'sum','total_gst':'sum'}).reset_index()
        fig1 = px.bar(prod, x='product_name', y='total_amount', title='Product-wise Revenue', 
                     color='total_amount', color_continuous_scale='Viridis')
        fig1.update_layout(height=400)
        st.plotly_chart(fig1, use_container_width=True)

    with tab2:
        prod = invoices.groupby('product_name').agg({'total_amount':'sum','total_gst':'sum'}).reset_index()
        fig2 = px.scatter(prod, x='total_amount', y='total_gst', size='total_amount', 
                         hover_name='product_name', title='Revenue vs GST by Product')
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)

    with tab3:
        monthly = invoices.groupby('month').agg({'total_amount':'sum','total_gst':'sum'}).reset_index()
        fig3 = px.line(monthly, x='month', y=['total_amount','total_gst'], 
                      title='Monthly Revenue and GST Trend', markers=True)
        fig3.update_layout(height=400, hovermode='x unified')
        st.plotly_chart(fig3, use_container_width=True)

    with tab4:
        st.markdown('<h4 style="color: #667eea;">📋 Recent Invoices</h4>', unsafe_allow_html=True)
        st.dataframe(invoices.sort_values('created_at', ascending=False).reset_index(drop=True), use_container_width=True)
else:
    st.info("📊 No invoices yet. Create your first invoice above to see the dashboard!")
