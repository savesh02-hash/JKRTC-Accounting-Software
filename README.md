# JKRTC Accounting Software

## Overview
A comprehensive, modern accounting system for JKRTC (Jammu & Kashmir Road Transport Corporation) with integrated cashbook management and multiple specialized ledgers.

### Features

#### Core Components
1. **Main Cashbook** - Dual-side (Receipts/Payments) entry system with Indian number formatting
2. **HSD Imprest Ledger** - Automated HSD fuel advance tracking with TDS integration
3. **Other Heads Imprest Ledger** - Non-HSD imprest management
4. **Spares Ledger** - Equipment parts and maintenance tracking (Spares, Tyres, Batteries)
5. **CHT Ledger** - Contractual Hired Transport payments and firm-wise summaries
6. **Subsidiary Ledger** - Multi-head accounting engine with debit/credit mapping
7. **Trial Balance Generator** - Fully integrated financial statement assembly

### Key Capabilities

- **Intelligent Data Auto-Fetch**: All ledgers automatically pull and categorize cashbook transactions
- **Multi-Month Navigation**: Seamless FY-based month selection with auto carry-forward closing balances
- **Indian Number Format**: All values displayed in Indian numbering system (e.g., 12,34,567.89)
- **Atomic Data Persistence**: Safe JSON storage with temporary file protection
- **Autocomplete Engine**: Historical particulars suggestions during data entry
- **Progressive YTD Calculations**: Year-to-date tracking across all ledgers
- **Excel Export**: Multi-sheet workbooks for each ledger and consolidated trial balance
- **Print Preview**: Formatted report generation for all modules

### Technology Stack
- **Framework**: Python 3.x with Tkinter GUI
- **Data Format**: JSON (atomic writes with .tmp safety)
- **Optional Export**: pandas + openpyxl (auto-installation prompts)

### Project Structure
```
JKRTC-Accounting-Software/
├── main.py                          # Entry point
├── README.md                        # This file
├── requirements.txt                 # Python dependencies
├── config/
│   └── config.json                 # Application settings
└── docs/
    ├── USER_GUIDE.md              # User documentation
    ├── ARCHITECTURE.md            # System design overview
    └── API_REFERENCE.md           # Internal module reference
```

### Installation & Setup

#### Prerequisites
- Python 3.7 or higher
- pip package manager

#### Quick Start
```bash
# Clone the repository
git clone https://github.com/savesh02-hash/JKRTC-Accounting-Software.git
cd JKRTC-Accounting-Software

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Usage Guide

#### Cashbook Entry
1. Select Financial Year and Month from the navigation bar
2. Click "ADD RECEIPT" or "ADD PAYMENT"
3. Enter transaction details (Date, Particulars, Amount, Type)
4. Particulars field supports autocomplete from historical entries
5. System auto-saves and updates opening/closing balances

#### Ledger Access
- Click respective ledger buttons to open specialized modules
- All ledgers auto-sync with cashbook data
- Manual adjustments can be added per ledger
- Export to Excel or Print Preview available in each module

#### Trial Balance
1. Ensure all ledger data is current
2. Click "Trial Balance" button
3. Set Inactive Bank Account balance if applicable
4. Review debit/credit alignment
5. Export or print final statement

### Data Management

#### File Organization
```
CashbookData_Perfect/
├── data_2026-27_April.json
├── data_2026-27_May.json
├── ...
├── opening_balance_2026-27_April.json
└── [Ledger-specific folders]
    ├── HSD_Imprest_Enhanced/
    ├── OtherHeads_Imprest_Data/
    ├── Spares_Ledger_Data/
    ├── CHT_Ledger_Data/
    ├── Subsidiary_Ledger_Data/
    └── TrialBalance_Data/
```

#### Backup
- Use "BACKUP DATA" button to create timestamped archives
- Automatic atomic writes prevent corruption on system failures

### Key Features by Module

#### HSD Imprest Ledger
- Auto-aggregates "Imprest for HSD" + TDS deductions
- Officer-wise tracking with opening/closing balances
- Manual adjustments for corrections
- Status indicators (Settled/Pending/Over Adjusted)

#### Spares Ledger
- Categorizes: Spares, Tyre/Tubes/Flaps, Batteries
- Monthly and Year-To-Date (YTD) progressive totals
- Cashbook + manual entries in single view

#### CHT Ledger
- Strict "CHT" keyword matching
- Net + TDS + Gross amount separation
- Firm-wise summary with itemized listings

#### Subsidiary Ledger
- 30+ standard accounting heads
- Exact head mapping with auto-categorization
- OS Wages gross engine (includes TDS + GST)
- Debit/Credit columns for trial balance alignment

#### Trial Balance
- Consolidated from all 5 ledgers + cashbook
- Monthly and progressive (YTD) columns
- Imbalance detection with warning flags
- Export to Excel for further analysis

### Configuration

Edit `config/config.json` to customize:
- Financial year range
- Standard accounting heads
- Data directory paths
- Theme colors (if extending)

### Troubleshooting

**Issue**: "Pandas not installed" on export
- **Solution**: Click "Install Pandas" in the prompt or run `pip install pandas openpyxl`

**Issue**: Opening balance not carry-forwarding
- **Solution**: Ensure previous month's data file exists and "Go" button is clicked to update period

**Issue**: Trial Balance doesn't balance
- **Solution**: Check individual ledgers for data inconsistencies; verify cashbook entries match ledger mappings

### API Reference

#### Core Functions

**`indian_format(number)`**
Converts float to Indian number format string.
```python
indian_format(1234567.89)  # Returns "12,34,567.89"
```

**`load_json_safe(filepath)`**
Safely loads JSON with error handling and corruption alerts.

**`atomic_write_json(filepath, data)`**
Writes JSON with temporary file protection.

### Performance Notes
- Efficiently handles 1000+ transactions per month
- Month-level filtering minimizes memory usage
- Lazy loading of historical data on demand

### Security & Data Integrity
- Atomic writes prevent incomplete saves
- No external API calls (all local processing)
- JSON backup-friendly format
- Manual data validation on all numeric inputs

### Future Enhancements
- Database backend migration (SQLite/PostgreSQL)
- Multi-user support with role-based access
- GST/TDS compliance reports
- Bank reconciliation module
- Real-time notifications

### License
Internal use for JKRTC, Jammu. All rights reserved.

### Support
For issues or feature requests, contact the development team.
