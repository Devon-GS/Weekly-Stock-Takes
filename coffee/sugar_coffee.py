from tkinter import *
from tkinter import messagebox
import database


def sugar_coffee():
	top = Toplevel()
	top.attributes('-topmost', 'true')
	# top.geometry("1150x550")
	top.title("Sugar For Coffee")

	# Date
	date_label = Label(top, text="Date:")
	date_label.grid(row=0, column=0, padx=10, pady=10)
	date_entry = Entry(top)
	date_entry.grid(row=0, column=1, padx=10, pady=10)

	# Sugar buy
	sugar_buy_label = Label(top, text="Bought Sugar (units):")
	sugar_buy_label.grid(row=2, column=0, padx=10, pady=10)
	sugar_buy_entry = Entry(top)
	sugar_buy_entry.grid(row=2, column=1, padx=10, pady=10)

	# Sugar on hand
	sugar_hand_label = Label(top, text="Sugar On Hand (g):")
	sugar_hand_label.grid(row=3, column=0, padx=10, pady=10)
	sugar_hand_entry = Entry(top)
	sugar_hand_entry.grid(row=3, column=1, padx=10, pady=10)

	# Sweentner buy
	sweetner_buy_label = Label(top, text="Bought Sweetner (units):")
	sweetner_buy_label.grid(row=4, column=0, padx=10, pady=10)
	sweetner_buy_entry = Entry(top)
	sweetner_buy_entry.grid(row=4, column=1, padx=10, pady=10)

	# Sweetner on hand
	sweetner_hand_label = Label(top, text="Sweetner On Hand (g):")
	sweetner_hand_label.grid(row=5, column=0, padx=10, pady=10)
	sweetner_hand_entry = Entry(top)
	sweetner_hand_entry.grid(row=5, column=1, padx=10, pady=10)
	
	
	def save():
		try:
			date = date_entry.get()
			sugar_buy = sugar_buy_entry.get()
			sugar_hand = sugar_hand_entry.get()
			sweetner_buy = sweetner_buy_entry.get()
			sweetner_hand = sweetner_hand_entry.get()

			# Send to database
			database.sugar_use_db(date, sugar_buy, sugar_hand, sweetner_buy, sweetner_hand)

			# Clear entry boxes
			date_entry.delete(0, END)
			sugar_buy_entry.delete(0, END)
			sugar_hand_entry.delete(0, END)
			sweetner_buy_entry.delete(0, END)
			sweetner_hand_entry.delete(0, END)

		except Exception as error:
			messagebox.showerror(title="Error", message=error)

	save_button = Button(top, text="Save", command=save)
	save_button.grid(row=7, column=0, columnspan=2, sticky=NSEW, padx=10, pady=10)