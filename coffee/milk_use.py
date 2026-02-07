from tkinter import *
from tkinter import messagebox
import database


def milk_usage():
	top = Toplevel()
	top.attributes('-topmost', 'true')
	# top.geometry("1150x550")
	top.title("Coffee Milk Used")

	# Date
	date_label = Label(top, text="Date:")
	date_label.grid(row=0, column=0, padx=10, pady=10)
	date_entry = Entry(top)
	date_entry.grid(row=0, column=1, padx=10, pady=10)

	# 2l Milk
	milk_two_label = Label(top, text="2 Liter Milk:")
	milk_two_label.grid(row=2, column=0, padx=10, pady=10)
	milk_two_entry = Entry(top)
	milk_two_entry.grid(row=2, column=1, padx=10, pady=10)

	# First name
	milk_one_label = Label(top, text="1 Liter Milk:")
	milk_one_label.grid(row=3, column=0, padx=10, pady=10)
	milk_one_entry = Entry(top)
	milk_one_entry.grid(row=3, column=1, padx=10, pady=10)
	

	# Last name
	milk_five_label = Label(top, text="500m Milk")
	milk_five_label.grid(row=4, column=0, padx=10, pady=10)
	milk_five_entry = Entry(top)
	milk_five_entry.grid(row=4, column=1, padx=10, pady=10)
	
	def save():
		try:
			date = date_entry.get()
			milk_two = milk_two_entry.get()
			milk_one = milk_one_entry.get()
			milk_five = milk_five_entry.get()

			if milk_two == '':
				milk_two = 0
			if milk_one == '':
				milk_one = 0
			if milk_five == '':
				milk_five =0

			# Sedn to database
			database.milk_use_db(date, milk_two, milk_one, milk_five)

			# Clear entry boxes
			date_entry.delete(0, END)
			milk_two_entry.delete(0, END)
			milk_one_entry.delete(0, END)
			milk_five_entry.delete(0, END)

		except Exception as error:
			messagebox.showerror(title="Error", message=error)

	save_button = Button(top, text="Save", command=save)
	save_button.grid(row=7, column=0, columnspan=2, sticky=NSEW, padx=10, pady=10)