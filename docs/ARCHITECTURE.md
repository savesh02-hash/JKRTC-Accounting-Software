# JKRTC Accounting Software - Architecture Overview

## System Architecture

### High-Level Components

```
┌─────────────────────────────────────────────────────────┐
│           Main Cashbook Application (Tkinter)           │
│                                                         │
│  ┌────────────────────────────────────────────────────┐ │
│  │  Navigation & Period Selection                     │ │
│  │  (Financial Year, Month, Auto-navigation)         │ │
│  └────────────────────────────────────────────────────┘ │
│                                                         │
│  ┌────────────────────────────────────────────────────┐ │
│  │  Opening Balance Management (Auto carry-forward)   │ │
│  └────────────────────────────────────────────────────┘ │
│                                                         │
│  ┌──────────────────┬──────────────────┐               │
│  │  Receipts Tree   │  Payments Tree   │               │
│  │  (Dual Entry)    │  (Dual Entry)    │               │
│  └──────────────────┴──────────────────┘               │
│                                                         │
│  ┌────────────────────────────────────────────────────┐ │
│  │  Closing Balance (Real-time Calculation)           │ │
│  └────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
            ↓
┌──────────────────────────────────────────────────────────┐
│              Specialized Ledger Modules                  │
│                                                          │
│  ┌────────────┬────────────┬────────────┬─────────────┐ │
│  │ HSD        │ Other Heads│ Spares     │ CHT         │ │
│  │ Imprest    │ Imprest    │ Ledger     │ Ledger      │ │
│  └────────────┴────────────┴────────────┴─────────────┘ │
│                                                          │
│  ┌───────────────────────────────────────────────────┐  │
│  │ Subsidiary Ledger (30+ heads, auto-categorization) │  │
│  └───────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
            ↓
┌──────────────────────────────────────────────────────────┐
│          Trial Balance Integration Engine                │
│                                                          │
│  ┌───────────────────────────────────────────────────┐  │
│  │ Aggregate All Ledgers + Cashbook Balances        │  │
│  │ Generate Consolidated Trial Balance              │  │
│  │ Detect Imbalances & Warnings                     │  │
│  └───────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
            ↓
┌──────────────────────────────────────────────────────────┐
│           Data Export & Reporting Layer                  │
│                                                          │
│  ├─ Excel Export (Multi-sheet Workbooks)               │
│  ├─ PDF/Print Preview (Formatted Reports)              │
│  └─ Backup & Archive System                            │
└──────────────────────────────────────────────────────────┘
```

## Data Flow

### Entry Creation Flow
```
1. User clicks "Add Receipt" / "Add Payment"
   ↓
2. Dialog opens with entry form
   ↓
3. Autocomplete engine suggests from historical particulars
   ↓
4. User enters: Date, Particulars, CV, Amount, Type (Cash/Bank)
   ↓
5. Validation: Date format, numeric amount, required fields
   ↓
6. Entry saved to in-memory list with UUID
   ↓
7. save_data() → atomic_write_json() → JSON file + .tmp protection
   ↓
8. UI updates: Trees refresh, balances recalculate
```

### Ledger Auto-Fetch Flow
```
1. Ledger module opens
   ↓
2. Scans CashbookData_Perfect/ for all data_*.json files
   ↓
3. Applies keyword matching rules (module-specific)
   ↓
4. For HSD: Matches "Imprest for HSD" + "TDS" on same date
   ↓
5. For Spares: Categorizes by type (Spares, Tyres, Batteries)
   ↓
6. For Subsidiary: Excludes HSD/Spares/CHT, auto-assigns to 30+ heads
   ↓
7. Transactions stored in ledger-specific JSON
   ↓
8. Manual adjustments merged with auto-fetched data for display
```

### Trial Balance Compilation
```
1. User opens Trial Balance window
   ↓
2. Reads opening_balance_*.json for cash/bank
   ↓
3. For each FY/Month combination up to current period:
   - Load HSD Imprest (adv + adj)
   - Load Other Heads Imprest (adv + adj)
   - Load Spares (by category)
   - Load CHT (net + tds totals)
   - Load Subsidiary (by head, debit/credit)
   - Load Cashbook (receipt/payment totals)
   ↓
4. Calculate progressive (YTD) for each account
   ↓
5. Sum all debits and credits
   ↓
6. If Dr ≠ Cr: Flag as imbalanced with difference amount
   ↓
7. Render in treeview or export to Excel
```

## Data Persistence

### File Structure
```
~/AppDir/
├── CashbookData_Perfect/
│   ├── data_2026-27_April.json
│   ├── data_2026-27_May.json
│   ├── ...
│   ├── opening_balance_2026-27_April.json
│   │
│   ├── HSD_Imprest_Enhanced/
│   │   ├── hsd_transactions.json
│   │   ├── adjustments.json
│   │   └── opening_balances.json (by officer)
│   │
│   ├── OtherHeads_Imprest_Data/
│   │   ├── hsd_transactions.json
│   │   ├── adjustments.json
│   │   └── opening_balances.json
│   │
│   ├── Spares_Ledger_Data/
│   │   ├── spares_transactions.json
│   │   └── spares_adjustments.json
│   │
│   ├── CHT_Ledger_Data/
│   │   └── cht_transactions.json
│   │
│   ├── Subsidiary_Ledger_Data/
│   │   ├── sub_transactions.json
│   │   └── sub_adjustments.json
│   │
│   └── TrialBalance_Data/
│       └── inactive_bank.json
```

### JSON Schema Examples

**Cashbook Entry**:
```json
{
  "id": "uuid-string",
  "date": "DD-MM-YYYY",
  "particulars": "Description",
  "cv": "CV-2026-001",
  "amount": 1000.00,
  "type": "cash|bank",
  "fy": "2026-27",
  "month": "April",
  "period": 1
}
```

**Ledger Transaction**:
```json
{
  "date": "DD-MM-YYYY",
  "particulars": "Description",
  "amount": 1000.00,
  "fy": "2026-27",
  "month": "April",
  "period": 1,
  "[ledger-specific fields]": "..."
}
```

## Key Algorithms

### 1. Opening Balance Auto Carry-Forward
```python
For each month from current_period back to period 1:
  1. Load previous month's data file
  2. Add all receipts to balance
  3. Subtract all payments from balance
  4. Result = opening balance for current month
```

### 2. Indian Number Formatting
```python
def indian_format(number):
  1. Convert to string with 2 decimals: "1234567.89"
  2. Split integer and decimal: ["1234567", "89"]
  3. Reverse integer: "7654321"
  4. Group in pairs from right: ["76", "54", "32", "1"]
  5. Reverse back and join with commas: "12,34,567"
  6. Append decimal: "12,34,567.89"
```

### 3. Atomic JSON Write (Crash Protection)
```python
def atomic_write_json(filepath, data):
  1. Create temporary file: filepath + ".tmp"
  2. Write all data to temporary file
  3. If write fails: exception caught, original file untouched
  4. If write succeeds: os.replace(tmp, original) - atomic OS operation
  5. Original file updated safely
```

### 4. YTD Calculation
```python
def get_ytd(head, column, current_period):
  total = 0
  For period 1 to current_period:
    1. Load transactions for that period
    2. Filter by head/category
    3. Sum the specified column
  return total
```

## Module Responsibilities

| Module | Responsibility |
|--------|----------------|
| PerfectCashbook | Dual-side entry, period navigation, opening/closing balance |
| HSDImprestEnhanced | Officer-wise HSD tracking, TDS aggregation |
| OtherHeadsImprestLedger | Non-HSD imprest management |
| SparesLedger | Equipment maintenance categorization |
| CHTLedger | CHT payments with firm-wise summary |
| SubsidiaryLedger | 30+ head accounting, auto-categorization |
| TrialBalance | Consolidated integration, imbalance detection |

## Performance Considerations

### Optimization Techniques
- **Month-level filtering**: Only load current month data for display
- **Lazy loading**: Historical data loaded only on navigation
- **Set-based lookups**: Autocomplete suggestions use set membership
- **Direct file path access**: No database overhead

### Scalability
- Handles 1000+ transactions per month
- 5+ years of data without significant slowdown
- UI responsiveness maintained with threading for long operations (if implemented)

## Security & Integrity

### Data Protection
1. **Atomic writes**: Temporary file mechanism prevents corruption
2. **JSON validation**: load_json_safe() with error messages
3. **No external APIs**: All processing local, no network exposure
4. **Manual validation**: All numeric inputs checked before save

### Audit Trail
- Each entry has creation timestamp (ISO format)
- FY and Month preserved for period tracking
- Entry IDs (UUID) enable deletion tracking

## Extension Points

### Adding a New Ledger
1. Inherit from base pattern (e.g., HSDImprestEnhanced)
2. Implement refresh_from_cashbook() with specific keyword matching
3. Add custom summary calculations
4. Register in main window ledger buttons

### Adding Export Format
1. Create export_to_[format]() method
2. Transform internal data to target format
3. Handle save dialog and user feedback

### Adding New Accounting Head
1. Add to standard_heads list in SubsidiaryLedger
2. Update _categorize() method with keyword matching
3. Test with sample cashbook data
