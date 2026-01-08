from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

HEADER_FILL = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)
NUMBER_FORMAT = "$#,##0.00"


FEBRUARY_2025 = [
    ("02/18/2025", "Inventory/COGS", "RNDC Payment 29529603", 5721.30),
    ("02/18/2025", "Inventory/COGS", "Premier Beverage FT367754581", 12228.28),
    ("02/18/2025", "Inventory/COGS", "SGWS of FL 3056254171", 14982.27),
    ("02/28/2025", "Inventory/COGS", "Premier Beverage FT369153320", 3074.28),
    ("02/28/2025", "Inventory/COGS", "SGWS of FL 3056254171", 7058.75),
    ("02/12/2025", "Banking Fees", "Service Charge", 93.67),
    ("02/10/2025", "Credit Card Payments", "AMEX Payment W1198", 5148.25),
    ("02/18/2025", "Credit Card Payments", "AMEX Payment W8666", 4000.00),
    ("02/24/2025", "Credit Card Payments", "AMEX Payment W8488", 1000.00),
    ("02/26/2025", "Credit Card Payments", "AMEX Payment W8432", 3000.00),
    ("02/10/2025", "Loan Payments", "Capital One Auto - Aheliya Etwaru", 396.57),
    ("02/10/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 10000.00),
    ("02/11/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 10000.00),
    ("02/12/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 9000.00),
    ("02/13/2025", "Inter-account Transfers", "Funds Transfer to XXXXXX6021", 6000.00),
    ("02/24/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5569", 500.00),
    ("02/24/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 600.00),
    ("02/25/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5569", 2000.00),
    ("02/25/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 2000.00),
    ("02/26/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 4800.00),
    ("02/26/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5569", 5000.00),
    ("02/26/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 10000.00),
    ("02/27/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 2000.00),
    ("02/27/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5569", 9000.00),
    ("02/27/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5569", 13000.00),
    ("02/03/2025", "Fuel & Transportation", "Tesla Supercharger", 4.24),
    ("02/03/2025", "Fuel & Transportation", "Tesla Supercharger", 7.82),
    ("02/03/2025", "Fuel & Transportation", "Tesla Supercharger", 13.53),
    ("02/03/2025", "Fuel & Transportation", "Tesla Supercharger", 20.22),
    ("02/03/2025", "Food & Dining", "Mr and Mrs Crab, Sanford FL", 16.91),
    ("02/03/2025", "Food & Dining", "7-Eleven 25063, Sanford FL", 23.53),
    ("02/03/2025", "Shipping & Logistics", "UPS Adjustment", 18.88),
    ("02/03/2025", "Shipping & Logistics", "USPS Stamps Endicia", 50.00),
    ("02/03/2025", "Shipping & Logistics", "USPS Stamps Endicia", 70.00),
    ("02/10/2025", "Shipping & Logistics", "USPS Stamps Endicia", 100.00),
    ("02/12/2025", "Subscriptions & Services", "Flaviar Marketplace", 20.16),
    ("02/03/2025", "Technology & Office", "Apple Cash Balance", 60.00),
    ("02/10/2025", "Technology & Office", "Apple Cash Balance", 20.00),
    ("02/10/2025", "Technology & Office", "Apple Cash Balance", 20.00),
    ("02/10/2025", "Technology & Office", "Apple Cash Balance", 50.00),
]


MARCH_2025 = [
    ("03/03/2025", "Inventory/COGS", "Park Street Imports TSK20204", 2393.82),
    ("03/04/2025", "Inventory/COGS", "SGWS of FL 3056254171", 11822.25),
    ("03/06/2025", "Inventory/COGS", "Premier Beverage FT370218467", 10143.77),
    ("03/06/2025", "Inventory/COGS", "SGWS of FL 3056254171", 21104.95),
    ("03/12/2025", "Inventory/COGS", "WeShipExpress Purchase", 14117.03),
    ("03/13/2025", "Inventory/COGS", "Premier Beverage FT371290388", 890.16),
    ("03/17/2025", "Inventory/COGS", "RNDC Payment 30378820", 4665.84),
    ("03/17/2025", "Inventory/COGS", "SGWS of FL 3056254171", 23424.48),
    ("03/24/2025", "Inventory/COGS", "SGWS of FL 3056254171", 4338.75),
    ("03/24/2025", "Inventory/COGS", "SGWS of FL 3056254171", 8100.00),
    ("03/31/2025", "Inventory/COGS", "SGWS of FL 3056254171", 9984.72),
    ("03/12/2025", "Banking Fees", "Service Charge", 55.50),
    ("03/03/2025", "Credit Card Payments", "AMEX Payment M3140", 4028.47),
    ("03/06/2025", "Credit Card Payments", "AMEX Payment M9650", 3000.00),
    ("03/10/2025", "Credit Card Payments", "Chase Credit Card Payment", 1000.00),
    ("03/11/2025", "Credit Card Payments", "Capital One Online Payment", 500.00),
    ("03/14/2025", "Credit Card Payments", "AMEX Payment M4930", 5000.00),
    ("03/20/2025", "Credit Card Payments", "Bank of America Visa Payment", 3200.00),
    ("03/20/2025", "Credit Card Payments", "Bank of America Visa Payment", 10000.00),
    ("03/20/2025", "Credit Card Payments", "AMEX Payment M8208", 11752.74),
    ("03/21/2025", "Credit Card Payments", "Chase Credit Card Payment", 1000.00),
    ("03/25/2025", "Credit Card Payments", "AMEX Payment M1704", 2500.00),
    ("03/26/2025", "Credit Card Payments", "Chase Credit Card Payment", 1000.00),
    ("03/26/2025", "Credit Card Payments", "AMEX Payment M0552", 1500.00),
    ("03/31/2025", "Credit Card Payments", "AMEX Payment M8360", 500.00),
    ("03/31/2025", "Credit Card Payments", "AMEX Payment M7978", 1891.40),
    ("03/31/2025", "Credit Card Payments", "AMEX Payment M9682", 9500.00),
    ("03/31/2025", "Credit Card Payments", "AMEX Payment M9054", 10000.00),
    ("03/10/2025", "Loan Payments", "Capital One Auto - Aheliya Etwaru", 396.57),
    ("03/06/2025", "Insurance", "Braishfield Associates", 2652.30),
    ("03/27/2025", "Insurance", "RT Specialty LLC", 2652.30),
    ("03/20/2025", "Taxes", "FL Dept Revenue Sales Tax C01", 5144.05),
    ("03/12/2025", "Utilities & Communications", "Spectrum Internet", 185.00),
    ("03/03/2025", "Subscriptions & Services", "Flaviar Marketplace", 73.53),
    ("03/05/2025", "Subscriptions & Services", "SamsClub MasterCard Payment", 865.05),
    ("03/14/2025", "Subscriptions & Services", "PayPal Fee", 365.24),
    ("03/24/2025", "Subscriptions & Services", "Stripe Transfer", 505.25),
    ("03/24/2025", "Subscriptions & Services", "Monsieur Touton Agent Payment", 1291.78),
    ("03/31/2025", "Subscriptions & Services", "Synter Resources 4INFO", 1636.36),
    ("03/03/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 3000.00),
    ("03/07/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 3000.00),
    ("03/07/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 7000.00),
    ("03/11/2025", "Inter-account Transfers", "Outgoing Wire Transfer", 15000.00),
    ("03/14/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 1000.00),
    ("03/14/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 1000.00),
    ("03/17/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5569", 10000.00),
    ("03/19/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 1500.00),
    ("03/19/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 1500.00),
    ("03/26/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 2700.00),
    ("03/26/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 8500.00),
    ("03/31/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 8000.00),
    ("03/03/2025", "Miscellaneous", "RP Resident Dire Web Payment", 2.95),
    ("03/03/2025", "Miscellaneous", "Lake Monroe RD Web Payment", 2251.00),
    ("03/10/2025", "Miscellaneous", "Bank of America Account Verify", 0.71),
]


APRIL_2025 = [
    ("04/02/2025", "Inventory/COGS", "SGWS of FL 3056254171", 2975.00),
    ("04/02/2025", "Inventory/COGS", "RNDC Payment 30844381", 11746.28),
    ("04/02/2025", "Inventory/COGS", "SGWS of FL 3056254171", 14293.68),
    ("04/02/2025", "Inventory/COGS", "Premier Beverage FT368320792", 70200.00),
    ("04/09/2025", "Inventory/COGS", "SGWS of FL 3056254171", 13350.00),
    ("04/11/2025", "Inventory/COGS", "RNDC Payment 31151037", 3150.00),
    ("04/14/2025", "Inventory/COGS", "SGWS of FL 3056254171", 2967.08),
    ("04/21/2025", "Inventory/COGS", "SGWS of FL 3056254171", 25751.87),
    ("04/24/2025", "Inventory/COGS", "SGWS of FL 3056254171", 1260.00),
    ("04/24/2025", "Inventory/COGS", "RNDC Payment 31518181", 6833.20),
    ("04/29/2025", "Inventory/COGS", "Liberation Distributors", 1416.00),
    ("04/03/2025", "Banking Fees", "Overdraft/Return Item Fee", 37.00),
    ("04/10/2025", "Banking Fees", "Service Charge", 105.50),
    ("04/24/2025", "Banking Fees", "Overdraft Transfer Fee", 12.00),
    ("04/30/2025", "Banking Fees", "Overdraft Fee", 37.00),
    ("04/30/2025", "Banking Fees", "Overdraft Transfer Fee", 12.00),
    ("04/07/2025", "Credit Card Payments", "AMEX Payment M7322", 2500.00),
    ("04/08/2025", "Credit Card Payments", "Chase Credit Card Payment", 1000.00),
    ("04/09/2025", "Credit Card Payments", "Bank of America Visa Payment", 2000.00),
    ("04/09/2025", "Credit Card Payments", "Bank of America MC Payment", 5000.00),
    ("04/10/2025", "Credit Card Payments", "AMEX Payment M7130", 4000.00),
    ("04/11/2025", "Credit Card Payments", "Capital One Online Payment", 3000.00),
    ("04/14/2025", "Credit Card Payments", "AMEX Payment M7834", 200.00),
    ("04/14/2025", "Credit Card Payments", "AMEX Payment M6908", 300.00),
    ("04/15/2025", "Credit Card Payments", "Chase Credit Card Payment", 1000.00),
    ("04/18/2025", "Credit Card Payments", "AMEX Payment M3894", 5000.00),
    ("04/21/2025", "Credit Card Payments", "Bank of America MC Payment", 10000.00),
    ("04/22/2025", "Credit Card Payments", "Chase Credit Card Payment", 1000.00),
    ("04/09/2025", "Loan Payments", "Capital One Auto - Aheliya Etwaru", 396.57),
    ("04/28/2025", "Loan Payments", "Headway Capital", 8112.72),
    ("04/18/2025", "Insurance", "Allstate Insurance", 628.11),
    ("04/21/2025", "Taxes", "FL Dept Revenue Sales Tax C01", 5880.53),
    ("04/14/2025", "Utilities & Communications", "Spectrum Internet", 185.00),
    ("04/02/2025", "Subscriptions & Services", "Flaviar Marketplace", 32.37),
    ("04/02/2025", "Subscriptions & Services", "PayPal Fee", 59.95),
    ("04/03/2025", "Subscriptions & Services", "Flaviar Marketplace", 20.96),
    ("04/14/2025", "Subscriptions & Services", "Flaviar Marketplace", 69.05),
    ("04/21/2025", "Subscriptions & Services", "Stripe Transfer", 500.00),
    ("04/21/2025", "Subscriptions & Services", "Huntington Banks Payment", 624.58),
    ("04/25/2025", "Subscriptions & Services", "PayPal Fee", 44.03),
    ("04/29/2025", "Subscriptions & Services", "Synter Resources 4INFO", 1636.36),
    ("04/07/2025", "Technology & Office", "eBay Purchase", 6.53),
    ("04/14/2025", "Technology & Office", "eBay Purchase", 17.99),
    ("04/04/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 75000.00),
    ("04/07/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 15000.00),
    ("04/09/2025", "Inter-account Transfers", "Cashier Check Purchase", 70235.00),
    ("04/09/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 7000.00),
    ("04/16/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX5577", 30000.00),
    ("04/21/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 52000.00),
    ("04/25/2025", "Inter-account Transfers", "Outgoing Wire Transfer", 20000.00),
    ("04/29/2025", "Inter-account Transfers", "5/3 Online Transfer to XXXXXX6021", 6000.00),
]


MONTH_DATA = {
    "February 2025": FEBRUARY_2025,
    "March 2025": MARCH_2025,
    "April 2025": APRIL_2025,
}


def _format_worksheet(worksheet):
    worksheet.column_dimensions["A"].width = 12
    worksheet.column_dimensions["B"].width = 35
    worksheet.column_dimensions["C"].width = 45
    worksheet.column_dimensions["D"].width = 15

    worksheet["A1"] = "Date"
    worksheet["B1"] = "Category"
    worksheet["C1"] = "Description"
    worksheet["D1"] = "Amount"

    for cell in ("A1", "B1", "C1", "D1"):
        worksheet[cell].fill = HEADER_FILL
        worksheet[cell].font = HEADER_FONT
        worksheet[cell].alignment = Alignment(horizontal="center", vertical="center")
        worksheet[cell].border = BORDER


def _populate_transactions(worksheet, transactions):
    for row_index, (date, category, description, amount) in enumerate(transactions, start=2):
        worksheet[f"A{row_index}"] = date
        worksheet[f"B{row_index}"] = category
        worksheet[f"C{row_index}"] = description
        worksheet[f"D{row_index}"] = amount
        worksheet[f"D{row_index}"].number_format = NUMBER_FORMAT

        for column in ("A", "B", "C", "D"):
            worksheet[f"{column}{row_index}"].border = BORDER

    total_row = len(transactions) + 2
    worksheet[f"C{total_row}"] = "TOTAL"
    worksheet[f"C{total_row}"].font = Font(bold=True)
    worksheet[f"D{total_row}"] = f"=SUM(D2:D{total_row - 1})"
    worksheet[f"D{total_row}"].font = Font(bold=True)
    worksheet[f"D{total_row}"].number_format = NUMBER_FORMAT


def create_expense_workbook(output_path: Path) -> None:
    workbook = Workbook()
    workbook.remove(workbook.active)

    for title, transactions in MONTH_DATA.items():
        worksheet = workbook.create_sheet(title)
        _format_worksheet(worksheet)
        _populate_transactions(worksheet, transactions)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(output_path)


def parse_args() -> Path:
    parser = ArgumentParser(description="Create the monthly expense workbook for E&I Logistics.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("E&I_Logistics_Expenses_by_Month.xlsx"),
        help="File path where the workbook should be written.",
    )
    args = parser.parse_args()
    return args.output


def main() -> None:
    output_path = parse_args()
    create_expense_workbook(output_path)
    print(f"Workbook created: {output_path}")
    for month, transactions in MONTH_DATA.items():
        print(f" - {month}: {len(transactions)} transactions")


if __name__ == "__main__":
    main()
