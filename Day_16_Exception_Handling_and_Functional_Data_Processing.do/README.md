# Day 16 – Python Data Processing and Analytics

This folder contains all three assignment sets from the Day 16 PDF, arranged for direct upload to the GitHub repository.

## Assignment sets

- **SET1 – Payment File Ingestion:** CSV generation and reading, custom exception hierarchy, context managers, validation, duplicate detection, `Counter`, aggregation, and error reporting.
- **SET2 – Server Log Analytics:** generator-based log parsing, malformed-record handling, `itertools`, hourly grouping, service-level analysis, maximum response time, and performance/memory comparison.
- **SET3 – Sales Analytics:** joining customer, product, order and order-item data; data-quality exceptions; sales analytics with `Counter` and `defaultdict`; multi-level grouping; Python-versus-SQL reconciliation; loop-versus-comprehension comparison.

## Requirements

- Python 3.10 or newer recommended.
- No third-party Python packages are required.

## Run on macOS / VS Code

Open this `DAY_16` folder in VS Code. In the integrated terminal, run each set separately:

```bash
python3 SET1/driver/main.py
python3 SET2/driver/main.py
python3 SET3/driver/main.py
```

Each program creates its runtime input/output files inside that set's `src/` folder. For example, SET1 creates `payments.csv`, `valid_payments.csv`, `payment_error_summary.txt`, and `audit.log`. SET2 creates `server.log`. SET3 creates `reconciliation_report.txt`.

The `Expected_Result_1.png` and `Expected_Result_2.png` files in each set show representative console output. Performance timings can vary by computer.

## Folder structure

```text
DAY_16/
├── README.md
├── Day16_Documentation.md
├── requirements.txt
├── .gitignore
├── SET1/
│   ├── README.md
│   ├── Expected_Result_1.png
│   ├── Expected_Result_2.png
│   ├── driver/
│   │   ├── __init__.py
│   │   └── main.py
│   └── src/
│       └── README.md
├── SET2/
│   ├── README.md
│   ├── Expected_Result_1.png
│   ├── Expected_Result_2.png
│   ├── driver/
│   │   ├── __init__.py
│   │   └── main.py
│   └── src/
│       └── README.md
└── SET3/
    ├── README.md
    ├── Expected_Result_1.png
    ├── Expected_Result_2.png
    ├── driver/
    │   ├── __init__.py
    │   └── main.py
    └── src/
        └── README.md
```
