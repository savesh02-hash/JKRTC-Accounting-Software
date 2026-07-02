# JKRTC Accounting Software - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Cashbook Operations](#cashbook-operations)
3. [Ledger Management](#ledger-management)
4. [Trial Balance](#trial-balance)
5. [Data Export](#data-export)
6. [FAQ](#faq)

## Getting Started

### First Launch
1. Run `python main.py`
2. Select current Financial Year (e.g., 2026-27)
3. Select current Month (e.g., April)
4. Click "Go" to load the month's data

### Interface Overview
- **Top Bar**: Financial Year and Month selector with navigation buttons
- **Opening Balance Section**: Current balances (auto-calculated except April)
- **Action Buttons**: Add/Edit/Delete entries, Export, Print, Backup
- **Ledger Quick-Links**: Direct access to specialized modules
- **Dual Treeview**: Receipts (left, green) and Payments (right, red)
- **Closing Balance**: Real-time calculation at the bottom

## Cashbook Operations

### Adding a Receipt
1. Click **"➕ ADD RECEIPT"**
2. Enter transaction date (DD-MM-YYYY)
3. Type particulars (start typing for autocomplete suggestions)
4. Enter Counter Voucher (CV) number (optional)
5. Enter amount in ₹
6. Select "💵 Cash" or "🏦 Bank"
7. Click **"Save"**

**Example**:
- Date: 05-04-2026
- Particulars: Grant-in-Aid from State Government
- CV: CV-2026-001
- Amount: 500000
- Type: Bank

### Adding a Payment
1. Click **"➕ ADD PAYMENT"**
2. Follow same steps as Receipt
3. Common payment particulars appear in autocomplete

**Autocomplete Feature**: As you type, previously-used particulars appear in a dropdown. Press Down arrow or click to select.

### Editing an Entry
1. Double-click the entry in either tree (Receipts or Payments)
2. OR select entry and click **"✏️ EDIT"**
3. Modify any field
4. Click **"Update"**

### Deleting an Entry
1. Select entry in tree
2. Click **"🗑 DELETE"**
3. Confirm deletion

### Navigating Months
- **"Go"**: Jump to selected FY and Month
- **"◄ Prev Month"**: Go to previous month (auto-wraps FY)
- **"Next Month ►"**: Go to next month (auto-wraps FY)
- **"Current Month"**: Jump to today's FY and Month

### Opening Balance Management
- **April**: Manually set using "✏️ Edit Opening Balance"
- **Other Months**: Auto-calculated from previous month's closing balance
- **Inter-Year Transition**: April FY2026-27 pulls March FY2025-26 closing as opening

## Ledger Management

### HSD Imprest Ledger 🛢️
**Purpose**: Track fuel (HSD) advances given to officers with TDS deductions.

**Auto-Fetch Rules**:
- Matches cashbook entries containing "Imprest for HSD"
- Combines with "TDS" entries on same date
- Displays as single line with aggregated amount

**Operations**:
1. Click **"🛢️ HSD IMPREST"** from main window
2. Select FY and Month, click "Go"
3. **Opening Balance Setting** (April only):
   - Select officer from dropdown
   - Enter opening advance amount
   - Click "Set Opening Balance"
4. **Manual Adjustments**:
   - Fill Officer, Date, Amount, Remarks
   - Click "➕ Add"
   - Double-click to edit, select and delete button to remove
5. Export or Print as needed

**Key Columns**:
- Officer-wise summary shows: Opening Bal → Monthly Imprest → Total → Adjustments → Closing Bal → Status
- Status: "Settled" (₹0 closing), "Pending" (remaining balance), "Over Adj" (over-adjusted)

### Other Heads Imprest 📕
**Purpose**: Non-HSD imprest tracking (e.g., contingency advances).

**Auto-Fetch**: Entries with "Imprest for Other Heads" keyword.

**Operations**: Identical to HSD Imprest module.

### Spares Ledger 📗
**Purpose**: Track equipment maintenance expenses (Spares, Tyres, Batteries).

**Categories**:
- Spares
- Tyre, Tubes & Flaps
- Batteries

**Operations**:
1. Click **"📗 SPARES"**
2. Auto-fetches matching cashbook entries
3. Add manual entries if needed:
   - Select Category
   - Enter Date, Amount, Remarks
   - Click "➕ Add"
4. Summary shows:
   - Monthly totals by category
   - YTD (Year-To-Date) progressive amounts

### CHT Ledger 📘
**Purpose**: Contractual Hired Transport payments tracking.

**Auto-Fetch**: Strict "CHT" keyword match, separates Net amount + TDS.

**Output**:
- Itemized list: Date, Firm, Net Amount, TDS, Gross Amount
- Monthly firm-wise summary
- YTD tracking

### Subsidiary Ledger 📓
**Purpose**: All other accounting heads (Salary, Rent, Utilities, etc.).

**30+ Standard Heads**:
Salary, Wages, Outsourced Wages, GPF, SLI, NPS, Gratuity, Office Expenses, Telephone, Electricity, Water, Rent, Licence, Legal Expenses, CHT, Road Toll, FASTag, Adda Tax, etc.

**Auto-Categorization**:
- Automatically assigns cashbook entries to appropriate heads
- "OS Wages Gross Engine": Combines wage payment + TDS + GST
- Excludes entries already assigned to HSD, Spares, or CHT

**Features**:
- Debit/Credit columns for trial balance alignment
- Manual adjustments for corrections
- YTD progressive tracking

## Trial Balance

### Generating Trial Balance
1. Ensure all ledgers are current (click "Refresh from Cashbook" in each)
2. From main window, click **"⚖️ TRIAL BALANCE"**
3. Set "Inactive Bank Account Balance" if applicable
4. Click "💾 Save & Recalculate"
5. Review the balance sheet:
   - Opening balances
   - All 5 ledgers aggregated
   - Closing balances
   - Debit/Credit totals

### Interpreting Results
- **Balanced**: Dr (Month) = Cr (Month) AND Dr (Progressive) = Cr (Progressive)
- **Imbalanced**: Red warning box shows difference amount

**Common Imbalance Causes**:
- Unreconciled cashbook entries
- Ledger auto-fetch keywords changed
- Manual adjustments not reflected

## Data Export

### Excel Export
1. In any module, click **"📊 EXPORT TO EXCEL"**
2. Choose save location and filename
3. Multi-sheet workbook created:
   - **Cashbook**: Receipts, Payments, Summary
   - **HSD Imprest**: Monthly Summary, Transactions
   - **Spares**: Monthly Summary, Cashbook Transactions, Manual Adjustments
   - **CHT**: Firm-wise Summary, Itemized Payments
   - **Subsidiary**: Head-wise Summary, Transactions
   - **Trial Balance**: Full consolidated statement

### Print Preview
1. Click **"🖨️ PRINT PREVIEW"**
2. Formatted report appears in new window
3. Adjustable via system printer settings
4. Can save as PDF

### Backup
1. Click **"💾 BACKUP DATA"**
2. Timestamped ZIP archive created
3. Stores all JSON data and configurations

## FAQ

**Q: How do I change the opening balance for a month other than April?**
A: Opening balances for May onwards auto-calculate from the previous month's closing. To override, create manual adjustments in the Subsidiary Ledger.

**Q: Why does autocomplete not show my previous entry?**
A: Autocomplete searches historical particulars from all saved months. Ensure the entry was saved properly.

**Q: Can I edit data in multiple months simultaneously?**
A: No, one month at a time. Navigate using "Go", "Prev", "Next" buttons.

**Q: What if Excel export says "Pandas not installed"?**
A: Click "Install Pandas" in the popup, or run: `pip install pandas openpyxl`

**Q: How do I know my data is saved?**
A: Status bar at bottom shows last action. Data auto-saves when you add/edit entries. Use "Backup" for additional safety.

**Q: Trial Balance shows imbalance. What should I do?**
A: 1) Review individual ledger summaries. 2) Check if cashbook entries are properly categorized. 3) Verify manual adjustments. 4) Use Excel export for detailed analysis.

**Q: Can I recover accidentally deleted entries?**
A: Yes, restore from backup file using standard file extraction tools.
