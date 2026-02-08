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
	records = get_data_db('lavazza')

	# Save the file
	save_path = get_save_path('Lavazza Viewer.xlsx')

	if not os.path.isfile(save_path):
		# Start woorkbook
		wb = Workbook()
		ws = wb.active

		# Format setup
		hd_format = NamedStyle(name="heading_format")
		hd_format.font = Font(bold=True, underline='single')

		# Register the style with the workbook
		wb.add_named_style(hd_format)

		headings = {'A': 10.75, 'B': 9.18, 'C': 9.18, 'D': 10.04, 'E': 16.04, 'F': 12.32, 'G': 10.46}

		# Headings
		ws['A1'] = 'Date'
		ws['B1'] = 'Start'
		ws['C1'] = 'Sales'
		ws['D1'] = 'Deliveries'
		ws['E1'] = 'Theoretical Total'
		ws['F1'] = 'Actual Count'
		ws['G1'] = 'Difference'
		ws.merge_cells('H1:J1')
		ws['H1'] = 'Comment'

		row = 0

		for rec in records:
			ws[f'A{2 + row}'] = rec[0]
			ws[f'B{2 + row}'] = f'=F{1 + row}'
			ws[f'C{2 + row}'] = float(rec[3])
			ws[f'D{2 + row}'] = int(rec[1])
			ws[f'E{2 + row}'] = f'=(B{2 + row} + D{2 + row})-C{2 + row}'
			ws[f'F{2 + row}'] = int(rec[2])
			ws[f'G{2 + row}'] = f'=E{2 + row} - F{2 + row}'
			ws.merge_cells(f'H{2 + row}:J{2 + row}')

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
		ws['H1'].style = 'heading_format'
		ws['H1'].alignment = Alignment(horizontal='center')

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

		headings = {'A': 10.75, 'B': 9.18, 'C': 9.18, 'D': 10.04, 'E': 16.04, 'F': 12.32, 'G': 10.46}

		# Headings
		ws['A1'] = 'Date'
		ws['B1'] = 'Start'
		ws['C1'] = 'Sales'
		ws['D1'] = 'Deliveries'
		ws['E1'] = 'Theoretical Total'
		ws['F1'] = 'Actual Count'
		ws['G1'] = 'Difference'
		ws.merge_cells('H1:J1')
		ws['H1'] = 'Comment'

		row = 0

		for rec in records:
			ws[f'A{2 + row}'] = rec[0]
			ws[f'B{2 + row}'] = f'=F{1 + row}'
			ws[f'C{2 + row}'] = float(rec[3])
			ws[f'D{2 + row}'] = int(rec[1])
			ws[f'E{2 + row}'] = f'=(B{2 + row} + D{2 + row})-C{2 + row}'
			ws[f'F{2 + row}'] = int(rec[2])
			ws[f'G{2 + row}'] = f'=E{2 + row} - F{2 + row}'
			ws.merge_cells(f'H{2 + row}:J{2 + row}')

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
		ws['H1'].style = 'heading_format'
		ws['H1'].alignment = Alignment(horizontal='center')

		try:
			wb.save(save_path)
			os.startfile(save_path)
		except Exception as error:
			messagebox.showerror(title='View Leave Error', message=error)