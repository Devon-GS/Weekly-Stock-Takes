from tkinter import *
from tkinter import messagebox
import database


def bean_coffee():
	top = Toplevel()
	top.attributes('-topmost', 'true')
	# top.geometry("1150x550")
	top.title("Bean Coffee")

	# Date
	date_label = Label(top, text="Date:")
	date_label.grid(row=0, column=0, padx=10, pady=10)
	date_entry = Entry(top)
	date_entry.grid(row=0, column=1, padx=10, pady=10)

	# Americano
	americano_label = Label(top, text="Americano:")
	americano_label.grid(row=2, column=0, padx=10, pady=10)
	americano_entry = Entry(top)
	americano_entry.grid(row=2, column=1, padx=10, pady=10)

	# Cafe creme
	creme_label = Label(top, text="Cafe Creme:")
	creme_label.grid(row=3, column=0, padx=10, pady=10)
	creme_entry = Entry(top)
	creme_entry.grid(row=3, column=1, padx=10, pady=10)
	
	# Cafe Latte
	latte_label = Label(top, text="Cafe Latte:")
	latte_label.grid(row=4, column=0, padx=10, pady=10)
	latte_entry = Entry(top)
	latte_entry.grid(row=4, column=1, padx=10, pady=10)
	
	# Cappuccino
	cappuccino_label = Label(top, text="Cappuccino:")
	cappuccino_label.grid(row=5, column=0, padx=10, pady=10)
	cappuccino_entry = Entry(top)
	cappuccino_entry.grid(row=5, column=1, padx=10, pady=10)
	
	# Flate white
	flat_label = Label(top, text="Flat White:")
	flat_label.grid(row=6, column=0, padx=10, pady=10)
	flat_entry = Entry(top)
	flat_entry.grid(row=6, column=1, padx=10, pady=10)
	
	def save():
		try:
			date = date_entry.get()
			ameri = americano_entry.get()
			creme = creme_entry.get()
			latte = latte_entry.get()
			cappu = cappuccino_entry.get()
			flat = flat_entry.get()

			# Send to database
			database.bean_use_db(date, ameri, creme, latte, cappu, flat)

			# Clear entry boxes
			date_entry.delete(0, END)
			date_entry.delete(0, END)
			americano_entry.delete(0, END)
			creme_entry.delete(0, END)
			latte_entry.delete(0, END)
			cappuccino_entry.delete(0, END)
			flat_entry.delete(0, END)

		except Exception as error:
			messagebox.showerror(title="Error", message=error)

	save_button = Button(top, text="Save", command=save)
	save_button.grid(row=7, column=0, columnspan=2, sticky=NSEW, padx=10, pady=10)