from tkinter import *
from tkinter import messagebox
import database


def lavazza_coffee():
	top = Toplevel()
	top.attributes('-topmost', 'true')
	# top.geometry("1150x550")
	top.title("Lavazza Coffee")

	# Date
	date_label = Label(top, text="Date:")
	date_label.grid(row=0, column=0, padx=10, pady=10)
	date_entry = Entry(top)
	date_entry.grid(row=0, column=1, padx=10, pady=10)

	# Deliveries
	deliveries_label = Label(top, text="Deliveries:")
	deliveries_label.grid(row=2, column=0, padx=10, pady=10)
	deliveries_entry = Entry(top)
	deliveries_entry.grid(row=2, column=1, padx=10, pady=10)

	# Actual Ccount
	count_label = Label(top, text="Actual Count:")
	count_label.grid(row=3, column=0, padx=10, pady=10)
	count_entry = Entry(top)
	count_entry.grid(row=3, column=1, padx=10, pady=10)
	
	
	def save():
		try:
			date = date_entry.get()
			delivery = deliveries_entry.get()
			count = count_entry.get()

			# Sedn to database
			database.lavazza_use_db(date, delivery, count)

			# Clear entry boxes
			date_entry.delete(0, END)
			deliveries_entry.delete(0, END)
			count_entry.delete(0, END)

		except Exception as error:
			messagebox.showerror(title="Error", message=error)

	save_button = Button(top, text="Save", command=save)
	save_button.grid(row=7, column=0, columnspan=2, sticky=NSEW, padx=10, pady=10)