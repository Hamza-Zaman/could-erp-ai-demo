# Cloud ERP AI Demo

This repository demonstrates a conceptual cloud-based ERP/CRM system using:
- **Azure SQL** for structured business data storage.
- **Python ETL** pipelines for integrating supplier, sales, and operational data.
- **Power BI** dashboards for real-time analytics.
- **AI module** for forecasting and decision support (FastAPI + ML model).

## Architecture Overview

```plaintext
+------------+       +-----------------+       +------------+
|  Data Src  | --->  | Azure SQL DB     | --->  | Power BI   |
| (CRM/ERP)  |       | (Data Warehouse) |       | Dashboards |
+------------+       +-----------------+       +------------+
        \
         \
          +------> AI Service (FastAPI + ML model)
```

## Status
This is a work-in-progress demo.  
I am currently adding anonymised code and synthetic datasets.

## Roadmap
1. Define ERP database schema ✅
2. Build ETL scripts for data ingestion 🔄
3. Add AI prediction endpoint ✅
4. Integrate with Power BI 🔄
5. Add full documentation and sample dashboards 🔄

## License
MIT License
