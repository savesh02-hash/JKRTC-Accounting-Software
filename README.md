# JKRTC Accounting Software

A comprehensive, modern accounting system for JKRTC with integrated ledgers and trial balance functionality.

## Features

- **Cashbook Module**: Integrated receipts and payments tracking
- **HSD Imprest Ledger**: Imprest tracking with TDS deductions
- **Other Heads Imprest**: Alternative head imprest management
- **Spares Ledger**: Bill payment tracking for spares, tyres, and batteries
- **CHT Ledger**: Contractual Hired Transport payments
- **Subsidiary Ledger**: Complete head-wise debit/credit mapping
- **Trial Balance**: Unified financial statement generation
- **Modern UI**: Clean, attractive interface with themes
- **Data Persistence**: Safe JSON-based storage with atomic writes

## Structure

```
├── main.py                 # Application entry point
├── modules/
│   ├── theme.py           # UI theme management
│   ├── database.py        # Data persistence layer
│   ├── cashbook.py        # Cashbook module
│   ├── ledgers/
│   │   ├── hsd_imprest.py
│   │   ├── other_heads.py
│   │   ├── spares.py
│   │   ├── cht.py
│   │   └── subsidiary.py
│   └── trial_balance.py   # Trial balance engine
└── data/                  # Runtime data storage
```

## Requirements

- Python 3.8+
- tkinter (usually included with Python)
- pandas (for Excel export)
- openpyxl (for Excel formatting)

## Installation

```bash
pip install pandas openpyxl
```

## Usage

```bash
python main.py
```

## Version

1.0.0 (Stable)
