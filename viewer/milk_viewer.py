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
	records = get_data_db('milkUsage')

	# Save the file
	save_path = get_save_path('Milk Viewer.xlsx')

	if not os.path.isfile(save_path):
		wb = Workbook()
		ws = wb.active
		
		# Format setup
		hd_format = NamedStyle(name="heading_format")
		hd_format.font = Font(bold=True, underline='single')

		# Register the style with the workbook
		wb.add_named_style(hd_format)

		headings = {'A': 10.75, 'B': 9.18, 'C': 9.18, 'D': 9.18, 'E': 12.18, 'F': 9.18}
		
		# Headings
		ws['A1'] = 'Date'
		ws['B1'] = '2L'
		ws['C1'] = '1L'
		ws['D1'] = '500m'
		ws['E1'] = 'Coffees Sold'
		ws['F1'] = 'Usage'
		ws.merge_cells('G1:I1')
		ws['G1'] = 'Comment'

		row = 0

		for rec in records:
			ws[f'A{2 + row}'] = rec[0]
			ws[f'B{2 + row}'] = int(rec[1])
			ws[f'C{2 + row}'] = int(rec[2])
			ws[f'D{2 + row}'] = int(rec[3])
			ws[f'E{2 + row}'] = float(rec[4])
			ws[f'F{2 + row}'] = float(rec[5])
			ws.merge_cells(f'G{2 + row}:I{2 + row}')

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
		ws['G1'].style = 'heading_format'
		ws['G1'].alignment = Alignment(horizontal='center')

		try:
			wb.save(save_path)
			os.startfile(save_path)
		except Exception as error:
			messagebox.showerror(title='View Leave Error', message=error)
		
	else:
		# Format setup
		hd_format = NamedStyle(name="heading_format")
		hd_format.font = Font(bold=True, underline='single')

		headings = {'A': 10.75, 'B': 9.18, 'C': 9.18, 'D': 9.18, 'E': 12.18, 'F': 9.18}

		# Start woorkbook
		wb = load_workbook(save_path)
		ws = wb.active

		# Headings
		ws['A1'] = 'Date'
		ws['B1'] = '2L'
		ws['C1'] = '1L'
		ws['D1'] = '500m'
		ws['E1'] = 'Coffees Sold'
		ws['F1'] = 'Usage'
		ws.merge_cells('G1:I1')
		ws['G1'] = 'Comment'

		row = 0

		for rec in records:
			ws[f'A{2 + row}'] = rec[0]
			ws[f'B{2 + row}'] = int(rec[1])
			ws[f'C{2 + row}'] = int(rec[2])
			ws[f'D{2 + row}'] = int(rec[3])
			ws[f'E{2 + row}'] = float(rec[4])
			ws[f'F{2 + row}'] = float(rec[5])
			ws.merge_cells(f'G{2 + row}:I{2 + row}')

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
		ws['G1'].style = 'heading_format'
		ws['G1'].alignment = Alignment(horizontal='center')

		try:
			wb.save(save_path)
			os.startfile(save_path)
		except Exception as error:
			messagebox.showerror(title='View Leave Error', message=error)