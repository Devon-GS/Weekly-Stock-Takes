import os
import sys
from tkinter import messagebox
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, NamedStyle, Font, Border, Side
from database import get_data_db


def get_save_path(filename):
	if getattr(sys, 'frozen', False):
		base_path = sys._MEIPASS
	else:
		base_path = os.path.dirname(os.path.abspath(__file__))

	return os.path.join(base_path, filename)

def viewer():
	records = get_data_db('coffeeBean')

	# Save the file
	save_path = get_save_path('Bean Viewer.xlsx')

	if not os.path.isfile(save_path):
		# Start woorkbook
		wb = Workbook()
		ws = wb.active

		# Format setup
		hd_format = NamedStyle(name="heading_format")
		hd_format.font = Font(bold=True, underline='single')

		# Register the style with the workbook
		wb.add_named_style(hd_format)

		headings = {'A': 10.75, 'B': 10.61, 'C': 11.32, 'D': 9.89, 'E': 11.18, 'F': 10.32, 'G': 13.75, 'H': 11.32, 'I': 13.89, 'J': 9.18}

		# Headings
		ws['A1'] = 'Date'
		ws['B1'] = 'Americano'
		ws['C1'] = 'Cafe Creme'
		ws['D1'] = 'Cafe Latte'
		ws['E1'] = 'Cappuccino'
		ws['F1'] = 'Flat White'
		ws['G1'] = 'Machine Total'
		ws['H1'] = 'Coffee Sales'
		ws['I1'] = 'Machine Sales'
		ws['J1'] = 'Balance'
		ws.merge_cells('K1:M1')
		ws['K1'] = 'Comment'

		row = 0

		for rec in records:
			ws[f'A{2 + row}'] = rec[0]
			ws[f'B{2 + row}'] = int(rec[1])
			ws[f'C{2 + row}'] = int(rec[2])
			ws[f'D{2 + row}'] = int(rec[3])
			ws[f'E{2 + row}'] = int(rec[4])
			ws[f'F{2 + row}'] = int(rec[5])
			ws[f'G{2 + row}'] = int(rec[6])
			ws[f'H{2 + row}'] = float(rec[7])
			ws[f'I{2 + row}'] = f'=G{2 + row}-G{1 + row}'
			ws[f'J{2 + row}'] = f'=H{2 + row}-I{2 + row}'
			ws.merge_cells(f'K{2 + row}:M{2 + row}')

			row += 1

		# Format cells
		for col, size in headings.items():
			ws.column_dimensions[col].width = size
			ws[f'{col}1'].style = 'heading_format'

		# Align all coloumns
		for col in headings.keys():
			for cell in ws[col]:
				cell.alignment = Alignment(horizontal='center')

		# Merge cell format
		ws['K1'].style = 'heading_format'
		ws['K1'].alignment = Alignment(horizontal='center')

		try:
			wb.save(save_path)
			os.startfile(save_path)
		except Exception as error:
			messagebox.showerror(title='View Leave Error', message=error)
	else:
		# Start woorkbook
		wb = load_workbook(save_path)
		ws = wb.active

		# Format setup
		hd_format = NamedStyle(name="heading_format")
		hd_format.font = Font(bold=True, underline='single')

		headings = {'A': 10.75, 'B': 10.61, 'C': 11.32, 'D': 9.89, 'E': 11.18, 'F': 10.32, 'G': 13.75, 'H': 11.32, 'I': 13.89, 'J': 9.18}

		# Headings
		ws['A1'] = 'Date'
		ws['B1'] = 'Americano'
		ws['C1'] = 'Cafe Creme'
		ws['D1'] = 'Cafe Latte'
		ws['E1'] = 'Cappuccino'
		ws['F1'] = 'Flat White'
		ws['G1'] = 'Machine Total'
		ws['H1'] = 'Coffee Sales'
		ws['I1'] = 'Machine Sales'
		ws['J1'] = 'Balance'
		ws.merge_cells('K1:M1')
		ws['K1'] = 'Comment'

		row = 0

		for rec in records:
			ws[f'A{2 + row}'] = rec[0]
			ws[f'B{2 + row}'] = int(rec[1])
			ws[f'C{2 + row}'] = int(rec[2])
			ws[f'D{2 + row}'] = int(rec[3])
			ws[f'E{2 + row}'] = int(rec[4])
			ws[f'F{2 + row}'] = int(rec[5])
			ws[f'G{2 + row}'] = int(rec[6])
			ws[f'H{2 + row}'] = float(rec[7])
			ws[f'I{2 + row}'] = f'=G{2 + row}-G{1 + row}'
			ws[f'J{2 + row}'] = f'=H{2 + row}-I{2 + row}'
			ws.merge_cells(f'K{2 + row}:M{2 + row}')

			row += 1

		# Format cells
		for col, size in headings.items():
			ws.column_dimensions[col].width = size
			ws[f'{col}1'].style = 'heading_format'

		# Align all coloumns
		for col in headings.keys():
			for cell in ws[col]:
				cell.alignment = Alignment(horizontal='center')

        # Merge cell format
		ws['K1'].style = 'heading_format'
		ws['K1'].alignment = Alignment(horizontal='center')

		try:
			wb.save(save_path)
			os.startfile(save_path)
		except Exception as error:
			messagebox.showerror(title='View Leave Error', message=error)