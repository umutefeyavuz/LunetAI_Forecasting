# LunetAI Forecasting

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-%233F4F75.svg?style=for-the-badge&logo=plotly&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

### SME Sales Decision Support System

LunetAI Forecasting is a sales analysis and decision support system that I developed to help small and medium-sized enterprises (SMEs) transform their historical sales data into clear, actionable business intelligence.

The primary objective of this project is not merely to visualize past performance, but to analyze sales behavior, identify trends, and support strategic decision-making in areas such as inventory planning, product positioning, and revenue optimization. In line with the broader Lunet AI vision, the system prioritizes efficiency, accessibility, and real-world usability, operating as a fully local and lightweight solution suitable for CPU-based environments.

---

## Core Capabilities

### Executive Management Dashboard
Centralized monitoring of key performance indicators (KPIs), including total revenue, total quantity sold, and active product diversity.

### Sales Performance and Forecasting
Time-series analysis of monthly sales and revenue trends, complemented by short-term (three-month) predictive forecasts to support planning and anticipation of demand shifts.

### Product Trend Analysis
Automated identification of strengthening and declining products by comparing periodic performance changes over time.

### Decision Support Intelligence
Data-driven recommendations designed to assist operational decisions such as inventory restocking versus liquidation and product promotion versus discounting.

### Category-Level Analytics
Structural analysis of revenue distribution across product categories to reveal concentration risks and growth opportunities.

### Flexible Data Ingestion
Support for standardized CSV and Excel sales datasets, enabling seamless integration with existing business workflows.

---

## Technical Architecture

The system is implemented using a modular and maintainable Python-based architecture, with an emphasis on performance and long-term sustainability.

### Technologies

- **User Interface**: Streamlit-based web application with a professional, high-contrast dark theme.
- **Analytics Engine**: Pandas for high-performance data processing and NumPy for numerical computation.
- **Forecasting Layer**: Lightweight forecasting models implemented using scikit-learn and statsmodels.
- **Visualization**: Interactive Plotly charts optimized for analytical clarity.
- **Data Layer**: Fully local data processing to ensure privacy, offline operation, and low system overhead.

---

## Deployment Model

LunetAI Forecasting is packaged as a standalone Windows executable (.exe), allowing non-technical users to operate the system without installing Python, external libraries, or development tools.

### Usage
1. Navigate to the `dist/` directory.
2. Run `LunetAI_Forecasting.exe`.
3. The application initializes a local service and automatically opens the dashboard in the default web browser.

---

## Project Structure

```text
LunetAI_Forecasting/
├── app/          # User Interface components and configuration
├── core/         # Business logic, forecasting models, and analyzers
├── data/         # Sample datasets and user-provided inputs
├── dist/         # Standalone production executable
└── run_app.py    # Application entry point for packaging
```

---

LunetAI Forecasting represents my approach to making advanced analytics practical and accessible for SMEs—focused on clarity, performance, and decision impact rather than unnecessary complexity.

*Developed for Advanced Business Intelligence.*
