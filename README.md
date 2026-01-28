# FinTech GST Billing System 📊

A complete invoice generation and GST tax automation platform with interactive dashboards for billing, analytics, and financial insights. Built with Streamlit, SQLite, and Python.

---

## 🎯 Business Problem Statement

FinTech companies face recurring challenges:
- **Manual invoicing** takes time and is error-prone
- **Tax complexity** across multiple states requires specialized knowledge
- **Data visibility** on revenue, tax exposure, and product performance is limited
- **Compliance concerns** around GST calculation and documentation

This project provides an **end-to-end solution** that automates invoice generation, ensures tax accuracy, and enables real-time business insights through interactive dashboards.

---

## ✨ Key Features

### 1. **Automated Invoice Generation**
- Create professional invoices with a simple form
- Auto-generates unique Invoice IDs
- Calculates base price, taxes, and final amount
- Real-time GST computation based on location and product category

### 2. **Intelligent GST Engine**
- **State-aware logic**: Determines CGST/SGST for same-state or IGST for inter-state transactions
- **Category-based slabs**: 6 tax rates (0%, 5%, 12%, 18%, 28%) for different product categories
- **Accurate calculations**: Splits tax properly between Central and State components

### 3. **Interactive Dashboards** (4 Analytics Tabs)
- **Products Dashboard**: Bar chart showing sales by product
- **Revenue Analytics**: Scatter plot of revenue vs. GST collected
- **Monthly Trends**: Line chart of revenue over time
- **Raw Data Table**: Complete invoice history with download capability

### 4. **Professional Invoice Viewer**
- HTML-based invoice with modern styling
- Print-to-PDF functionality (browser native)
- Displays all invoice details: Invoice ID, product, amounts, taxes, dates

### 5. **Data Persistence**
- SQLite database stores all invoices
- Historical data for analysis and compliance
- Session state management for form handling

### 6. **Real-time Metrics**
- Total Revenue (Rs.)
- Total GST Collected (Rs.)
- Invoice Count

---

## 🏗️ System Architecture

```
fintech_gst_billing/
├── backend/                    # Core business logic
│   ├── gst_engine.py          # Tax calculation engine
│   ├── billing.py             # Invoice generation
│   ├── models.py              # Database schemas
│   ├── database.py            # SQLite connection
│   └── main.py                # FastAPI endpoints (optional)
│
├── frontend/
│   └── app.py                 # Streamlit dashboard interface
│
├── analytics/
│   └── business_analysis.ipynb # Jupyter for advanced analysis
│
├── data/
│   └── sample_products.csv     # Sample data for demo
│
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── GITHUB_SETUP.md            # GitHub push instructions
└── PROJECT_COMPLETION.md      # Project summary
```

### Component Breakdown

#### **Backend: gst_engine.py**
Handles GST calculation logic with state awareness and category mapping.

**GST Slab Mapping:**
- Financial Services: 18%
- Electronics: 12%
- Food Items: 5%
- Books: 0% (Exempt)
- Clothing: 5%
- Luxury Goods: 28%

**State Logic:**
- Same State → CGST (50%) + SGST (50%)
- Different State → IGST (100%)

#### **Backend: billing.py**
Manages invoice creation, calculates taxes, and stores in database.

#### **Frontend: app.py**
Streamlit dashboard with:
- Invoice creation form (5 input fields)
- Real-time validation
- Interactive Plotly charts
- HTML invoice viewer
- Session state management

#### **Database: models.py**
Two SQLAlchemy tables with proper relationships and audit trails.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip or conda
- VS Code (recommended)
- Git (for GitHub push)

### Installation

1. **Clone or download the project:**
```bash
cd fintech_gst_billing
```

2. **Create virtual environment:**
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
# or
source .venv/bin/activate  # On macOS/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Running the Application

**Start Streamlit Dashboard:**
```bash
streamlit run frontend/app.py
```

The app will open at `http://localhost:8501` in your browser.

---

## 📋 Usage Guide

### Creating an Invoice

1. **Fill the form** with:
   - Product Name (e.g., "API Services")
   - Category (dropdown: Financial, Electronics, Food, etc.)
   - Base Price (Rs.)
   - Buyer State (e.g., "Maharashtra")
   - Seller State (e.g., "Karnataka")

2. **Click "Generate Invoice"**
   - System calculates taxes automatically
   - Creates unique invoice ID
   - Stores in database

3. **View Invoice**
   - Professional HTML invoice appears
   - Shows all calculations
   - Use Ctrl+P or browser print to save as PDF

### Analyzing Data

1. **Products Tab**: See which products generate the most revenue
2. **Revenue Tab**: Analyze GST collected vs. revenue ratio
3. **Monthly Tab**: Track trends over time
4. **Data Tab**: Download complete invoice history

---

## 📊 GST Calculation Example

**Scenario (Different States):**
- Product: "Cloud Services"
- Category: "Financial Services" (18% GST)
- Base Price: Rs. 10,000
- Buyer: Maharashtra (MH)
- Seller: Karnataka (KA)

**Calculation:**
```
Base Price: Rs. 10,000
GST Rate: 18%
Total GST: Rs. 1,800
Tax Type: IGST (Different States)
IGST: Rs. 1,800

Final Amount: Rs. 11,800
```

**Scenario (Same State):**
- Same Product & Price
- Buyer: Maharashtra (MH)
- Seller: Maharashtra (MH)

**Calculation:**
```
Base Price: Rs. 10,000
GST Rate: 18%
Total GST: Rs. 1,800
Tax Type: CGST + SGST
CGST: Rs. 900 (50%)
SGST: Rs. 900 (50%)

Final Amount: Rs. 11,800
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit | Interactive web dashboard |
| **Backend** | Python 3.9+ | Core business logic |
| **Database** | SQLite | Local data persistence |
| **ORM** | SQLAlchemy | Database abstraction |
| **Data Processing** | Pandas, NumPy | Data manipulation & analysis |
| **Visualization** | Plotly Express | Interactive charts & graphs |
| **Invoicing** | HTML/CSS | Professional invoice styling |
| **API** | FastAPI | RESTful endpoints (optional) |
| **Analytics** | Jupyter Notebook | Advanced business insights |

---

## 📈 Learning Outcomes & Skills Demonstrated

### Core Competencies
✅ Full-stack application development (Backend + Frontend)
✅ Database design and SQLAlchemy ORM
✅ Tax calculation logic for compliance
✅ Real-time data visualization
✅ Session state management
✅ Professional UI/UX design

### Business Acumen
✅ GST taxation system (Indian context)
✅ Invoice generation workflows
✅ Financial data analysis
✅ Dashboard design for stakeholders
✅ Audit trail and compliance documentation

### Technical Skills
✅ Python programming (OOP, decorators, caching)
✅ Streamlit framework (widgets, forms, caching)
✅ SQLAlchemy ORM patterns
✅ Data visualization with Plotly
✅ HTML/CSS for professional styling
✅ Git version control

---

## 📁 Project Statistics

- **Total Lines of Code**: ~800
- **Core Modules**: 6
- **Database Tables**: 2
- **Dashboard Tabs**: 4
- **API Endpoints**: 3 (FastAPI, optional)
- **Test Products**: 6
- **Supported GST Slabs**: 6
- **States Supported**: All Indian states

---

## 🎓 Use Cases

### 1. **FinTech Company Operations**
- Automate invoice generation for B2B customers
- Track GST liability and GST input tax credit
- Generate compliance reports

### 2. **Educational Projects**
- Perfect for MBA/PGDM finance projects
- Demonstrates full application lifecycle
- Shows business process automation

### 3. **Portfolio Showcase**
- Shows full-stack capabilities
- Business logic + UX design
- Real-world problem-solving

### 4. **Interview Preparation**
- Explain technical architecture in interviews
- Demonstrate business thinking
- Show ability to design scalable systems

---

## 🔧 Advanced Features

### Database Schema Design
- Normalized tables for consistency
- Invoice table with timestamp tracking
- Unique invoice IDs for compliance
- Audit trail support

### Caching Strategy
- Product data cached with 5-second TTL
- Dashboard metrics auto-update
- Prevents redundant database queries

### Form Validation
- Required fields enforcement
- Numeric validation for amounts
- State name validation
- Category selection from dropdown

### Professional HTML Invoice
- Company details
- Invoice metadata (ID, date)
- Item details with tax breakdown
- Professional styling with purple gradient
- Print-friendly CSS

---

## 📝 Requirements

See `requirements.txt` for complete dependencies:

```
streamlit==1.53.1
pandas==2.0.0
numpy==1.24.0
sqlalchemy==2.0.0
plotly==5.14.0
```

---

## 🐛 Troubleshooting

### Database Issues
**Problem**: SQLite database lock
**Solution**: Delete `fintech_gst_billing.db` and restart app

### Dashboard Not Updating
**Problem**: Charts show old data
**Solution**: Streamlit implements 5-second cache TTL - wait a moment or refresh browser

### Invoice Not Generating
**Problem**: Form submission fails
**Solution**: Ensure all fields are filled and Seller State is valid

### Import Errors
**Problem**: Module not found
**Solution**: Activate virtual environment and reinstall: `pip install -r requirements.txt`

---

## 🌐 Deployment Considerations

### Local Development ✅
- SQLite database auto-creates on startup
- No external dependencies
- Perfect for demos and MVPs

### Production Readiness
For production deployment, consider:
- **Database**: PostgreSQL/MySQL instead of SQLite
- **Authentication**: User login system
- **Deployment**: Heroku, AWS, or cloud platform
- **Security**: API authentication, HTTPS
- **Backup**: Regular database backups
- **Monitoring**: Error tracking and logging

---

## 📞 Support & Documentation

### Files to Review
- [GITHUB_SETUP.md](GITHUB_SETUP.md) - Push project to GitHub
- [PROJECT_COMPLETION.md](PROJECT_COMPLETION.md) - Project summary & elevator pitch
- [analytics/business_analysis.ipynb](analytics/business_analysis.ipynb) - Advanced analysis template

### Resources
- [Streamlit Documentation](https://docs.streamlit.io)
- [SQLAlchemy ORM Guide](https://docs.sqlalchemy.org)
- [GST in India - Official](https://www.gst.gov.in)
- [Plotly Charts](https://plotly.com/python)

---

## 🚀 Next Steps & Enhancements

### Phase 2 Features
- User authentication & multi-user support
- Email invoice delivery
- Batch invoice generation
- Advanced tax scenarios (GST filing, ITC management)
- API for third-party integration
- Mobile app support
- Real-time collaboration

### Phase 3 Scalability
- Cloud database migration
- Microservices architecture
- Redis caching layer
- Background job processing
- Advanced analytics with ML

---

## 📄 License

This project is provided as an educational resource. Feel free to modify and use for learning purposes.

---

## 👨‍💻 About This Project

**Built with**: Python, Streamlit, SQLAlchemy, Plotly
**Purpose**: Demonstrate full-stack FinTech application development
**Target Audience**: Students, developers, business professionals
**Complexity Level**: Intermediate (Good portfolio project)
**Estimated Time**: 2-3 hours to understand codebase

---

## 📊 Invoice Example Output

```
╔════════════════════════════════════════════════════════════════╗
║              PROFESSIONAL TAX INVOICE                          ║
╠════════════════════════════════════════════════════════════════╣
║ Invoice ID: INV-a7b2c3d4                                      ║
║ Date: 2025-01-15                                              ║
╠════════════════════════════════════════════════════════════════╣
║ Product: Cloud Services                                        ║
║ Category: Financial Services                                   ║
║ Base Price: Rs. 10,000.00                                      ║
╠════════════════════════════════════════════════════════════════╣
║ CGST (9%):         Rs. 900.00                                  ║
║ SGST (9%):         Rs. 900.00                                  ║
║ Total GST:         Rs. 1,800.00                                ║
╠════════════════════════════════════════════════════════════════╣
║ TOTAL AMOUNT:      Rs. 11,800.00                               ║
╚════════════════════════════════════════════════════════════════╝
```

---

## 🎯 Interview Talking Points

1. **System Design**: "I designed a modular architecture separating GST logic, billing, and UI"
2. **Business Logic**: "The system intelligently handles CGST/SGST vs IGST based on state compliance"
3. **Database Design**: "Normalized schema with proper relationships and timestamp tracking"
4. **User Experience**: "Interactive dashboard with real-time data visualization for decision-making"
5. **Scalability**: "Foundation ready for PostgreSQL migration and microservices architecture"
6. **Problem Solving**: "Solved complex tax calculation with clean, maintainable code"

---

## ✅ Getting Started Checklist

- [ ] Clone/download project
- [ ] Create virtual environment
- [ ] Install requirements.txt
- [ ] Run `streamlit run frontend/app.py`
- [ ] Create test invoice
- [ ] View dashboard tabs
- [ ] Download invoice as PDF
- [ ] Review database contents
- [ ] Explore code structure
- [ ] Push to GitHub using GITHUB_SETUP.md

---

**Made with ❤️ for learning and professional growth**
