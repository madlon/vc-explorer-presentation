import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = Workbook()

# ============== CASH FLOWS SHEET ==============
ws_cashflows = wb.active
ws_cashflows.title = "Cash Flows"

# Header styling
header_fill = PatternFill(start_color="FF6B35", end_color="FF6B35", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
label_fill = PatternFill(start_color="9DBEBC", end_color="9DBEBC", fill_type="solid")

# Create year headers (Year 0 to Year 12)
years_header = ["Cash Flow Item"] + [f"Year {i}" for i in range(13)]
ws_cashflows.append(years_header)
for cell in ws_cashflows[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center")

# Paid-in Capital (spread over Years 1-3)
# Year 0: 0, Year 1: -20M, Year 2: -15M, Year 3: -15M, Years 4-12: empty
pic_row = ["Paid-in Capital (PIC)", 0, -20000000, -15000000, -15000000, 0, 0, 0, 0, 0, 0, "", "", ""]
ws_cashflows.append(pic_row)
ws_cashflows[2][0].font = Font(bold=True)
ws_cashflows[2][0].fill = label_fill

# Distributions (spread over Years 4-9, totaling €68M with more variation)
# Year 4: 8M, Year 5: 15M, Year 6: 18M, Year 7: 6M, Year 8: 12M, Year 9: 9M, Years 10-12: empty
dist_row = ["Distributions to LPs", 0, 0, 0, 0, 8000000, 15000000, 18000000, 6000000, 12000000, 9000000, "", "", ""]
ws_cashflows.append(dist_row)
ws_cashflows[3][0].font = Font(bold=True)
ws_cashflows[3][0].fill = label_fill

# Net Cash Flow row (combines PIC and Distributions)
net_cf_row = ["Net Cash Flow", 0, -20000000, -15000000, -15000000, 8000000, 15000000, 18000000, 6000000, 12000000, 9000000, "", "", ""]
ws_cashflows.append(net_cf_row)
ws_cashflows[4][0].font = Font(bold=True)
ws_cashflows[4][0].fill = label_fill

# Format currency cells
for col in range(2, 11):  # Format Years 0-9 only
    col_letter = get_column_letter(col)
    ws_cashflows[f"{col_letter}2"].number_format = '€#,##0'
    ws_cashflows[f"{col_letter}3"].number_format = '€#,##0'
    ws_cashflows[f"{col_letter}4"].number_format = '€#,##0'

# Column widths
ws_cashflows.column_dimensions['A'].width = 25
for col in range(2, 15):  # All year columns
    ws_cashflows.column_dimensions[get_column_letter(col)].width = 12

# Save workbook
wb.save('/Users/madslontoft/Documents/GitHub/EUF-pilot/exercise/vc_fund_exercise.xlsx')
print("✓ Excel workbook created: vc_fund_exercise.xlsx")
