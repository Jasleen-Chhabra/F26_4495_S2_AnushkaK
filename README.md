# SupplySight

**Inventory & Procurement Decision-Support System**
*Forecast Smarter. Reorder Better.*

CSIS 4495-002 Applied Research Project, Fall 2026, Douglas College

## Team

| Name | Student ID | Email |
| --- | --- | --- |
| Anushka Kshirsagar (Team Lead) | 300395615 | kshirsagara@student.douglascollege.ca |
| Jasleen Chhabra | 300413040 | chhabraj@student.douglascollege.ca |

**Instructor:** Padmapriya Arasanipalai Kandhadai

---

## Overview

Inventory and procurement decisions often depend on data that sits in different places: sales history in one report, stock in another, purchase orders in a separate system, and supplier lead times tracked manually. SupplySight brings these together in one browser-based application.

It combines historical sales, current inventory, incoming purchase orders and supplier information to:

- forecast future demand,
- project closing inventory over a 12-month horizon,
- detect the first projected shortage month,
- suggest **when** and **how much** to reorder, and
- let the user test "what-if" situations such as higher demand or delayed shipments.

SupplySight is a **decision-support** tool. It does not place purchase orders automatically; the final decision is always made by the user.

---

## Features

| Page | What it provides |
| --- | --- |
| **Overview** | Revenue YTD, inventory value, open PO value, products at risk, immediate purchasing actions (Immediate Action / Review Soon / Monitor), delayed POs, high-risk suppliers, priority purchasing list and revenue trend |
| **Sales & Financials** | Revenue YTD, estimated gross profit, estimated gross margin, top products by revenue and product performance |
| **Inventory & Procurement** | Inventory value, open PO value, delayed POs, open purchase order details and products requiring attention |
| **Supplier Management** | Select a supplier to view risk level, on-time delivery %, open/delayed/total orders, average lead time, open PO value, products supplied and delivery history |
| **SKU Analysis** | Category, supplier, lead time, pack size, selected forecast model, forecast demand, current inventory, open PO quantity, 12-month inventory projection, projected shortage month, suggested order date and suggested order quantity |
| **Scenario Planner** | Compare the normal plan with a scenario: demand increase (0%, 10%, 20%, 30%) and shipment delay (0, 15, 30, 45 days) |
| **Demand Forecast** | Selected forecasting model, forecast demand (units per month) and recent sales history for any SKU |

Forecasting methods are compared on historical sales using **MAE** and **MAPE**, and the most suitable method is selected automatically for each product.

---

## How the Decision Logic Works

**Inventory projection** (month by month, carried forward):

```
Closing Inventory = Opening Inventory + Incoming Purchase Orders - Forecast Demand
```

- **Projected shortage month:** the first month in which closing inventory becomes negative.
- **Suggested order date:** shortage month minus the supplier lead time.
- **Suggested order quantity:** approximately three months of forecast demand, rounded up to the product pack size.
- **Incoming supply:** open purchase orders are summed in the month their (scenario-adjusted) arrival date falls.

**Supplier risk rules** (project-defined, not an industry standard):

| Risk level | Condition |
| --- | --- |
| High | On-time delivery below 70% **or** 5 or more delayed open POs |
| Medium | On-time delivery below 85% **or** 2 to 4 delayed open POs |
| Low | All other suppliers |

---

## Data

The dataset is a **generated sample dataset** created for development and testing. It was produced with a Python script using AI assistance, and all names are **fictional**. It contains:

- about 300 SKUs and 10 suppliers,
- monthly sales from Jan 2022 to Sep 2026,
- selling prices and unit costs,
- inventory (snapshot date 07 Oct 2026),
- purchase orders with expected and actual arrival dates.

Files in `Implementation/Data/`:

- `products.csv`
- `inventory.csv`
- `purchase_orders.csv`
- `sales_monthly.csv`

---

## Technology

Python, Streamlit, pandas and Plotly. CSV files are used as the data source for easy reproducibility.

---

## Installation and How to Run

**Requirements:** Python 3.10 or newer, and Git.

1. Clone the repository:

   ```bash
   git clone https://github.com/Jasleen-Chhabra/F26_4495_S2_AnushkaK.git
   ```

2. Go to the application folder (the folder that contains `app.py`, `ui_theme.py` and `Data/`):

   ```bash
   cd F26_4495_S2_AnushkaK/Implementation
   ```

3. *(Optional)* Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Mac / Linux
   ```

   If you use Conda instead:

   ```bash
   conda activate csis4495
   ```

4. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the app from this folder:

   ```bash
   streamlit run app.py
   ```

   (or `python -m streamlit run app.py`)

6. Open the link shown in the terminal (usually http://localhost:8501).

### Quick installation check

- The app starts without Python or Streamlit errors.
- All four CSV files load successfully.
- All seven navigation pages open.
- Charts and tables render correctly.
- SKU selection and scenario controls update the output.

---

## Suggested Demo Flow

1. **Overview**: see which products need attention.
2. **SKU Analysis**: select a product and review stock, incoming POs and forecast demand.
3. Review the **projected shortage month**, **suggested order date** and **suggested order quantity**.
4. **Supplier Management**: check the supplier's reliability and risk level.
5. **Scenario Planner**: test higher demand or shipment delays.

---

## Repository Structure

```
F26_4495_S2_AnushkaK/
├── ReportsAndDocuments/   Proposal, progress reports, final report and user guide
├── Implementation/
│   ├── app.py             Main Streamlit application
│   ├── ui_theme.py        Colors, fonts and chart styling
│   ├── requirements.txt   Python dependencies
│   └── Data/              products.csv, inventory.csv, purchase_orders.csv, sales_monthly.csv
└── Misc/                  Other files
```

---

## Limitations

- The dataset is synthetic, so results demonstrate the logic and usability of the system but do not prove the same error rates or supplier-risk distribution in a real company.
- Estimated gross profit uses product unit cost only and excludes operating expenses; it is not net profit.
- Supplier risk thresholds are project-defined rules.
- The application supports decisions but does not create or send purchase orders.

## Future Improvements

- Connect to a live ERP, inventory database or procurement system.
- Add more advanced forecasting methods.
- Add safety stock, service-level targets and minimum order quantities.
- Track forecast accuracy over time.
- Add role-based access, scheduled data refresh and a purchase-order approval workflow.

---

## Documentation

The final report and user guide are in the `ReportsAndDocuments/` folder.

## AI Use

AI tools were used as a development and learning aid (code guidance, debugging, dataset generation and documentation wording). The team reviewed and tested all outputs. Details and the prompt history are in the final report.

## Status

**Final submission, Fall 2026.**
