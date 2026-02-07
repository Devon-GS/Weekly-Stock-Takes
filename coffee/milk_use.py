from tkinter import *


def milk_usage():
	top = Toplevel()
	top.attributes('-topmost', 'true')
	# top.geometry("1150x550")
	top.title("Coffee Milk Used")

	# 2l Milk
	milk_two_label = Label(top, text="ID:")
	milk_two_label.grid(row=0, column=0, padx=10, pady=10)
	milk_two_entry = Entry(top)
	milk_two_entry.grid(row=0, column=1, padx=10, pady=10)

	# # First name
	# fname_label = Label(top, text="First Name:")
	# fname_label.grid(row=1, column=0, padx=10, pady=10)
	# fname_entry = Entry(top)
	# fname_entry.grid(row=1, column=1, padx=10, pady=10)
	# fname_entry.insert(0,fname)
	# fname_entry.config(state='readonly')

	# # Last name
	# sname_label = Label(top, text="Last Name:")
	# sname_label.grid(row=2, column=0, padx=10, pady=10)
	# sname_entry = Entry(top)
	# sname_entry.grid(row=2, column=1, padx=10, pady=10)
	# sname_entry.insert(0,sname)
	# sname_entry.config(state='readonly')

	# # Leave taken (No. days)
	# leave_label = Label(top, text="Leave Taken in days:")
	# leave_label.grid(row=3, column=0, padx=10, pady=10)
	# leave_entry = Entry(top)
	# leave_entry.grid(row=3, column=1, padx=10, pady=10)

	# # Leave Start 
	# leave_start_label = Label(top, text="Leave Start Date:")
	# leave_start_label.grid(row=4, column=0, padx=10, pady=10)
	# leave_start_entry = Entry(top)
	# leave_start_entry.grid(row=4, column=1, padx=10, pady=10)
