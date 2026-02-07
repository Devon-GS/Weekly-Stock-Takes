from tkinter import *
from coffee.milk_use import milk_usage
from viewer.milk_viewer import viewer



root = Tk()

# WIDGETS
coffee_frame = LabelFrame(root, text="Coffee")
coffee_frame.pack(fill="x", expand="no", padx=20)


milk_button = Button(coffee_frame, text='Milk Usage', width=12, command=milk_usage)
milk_button.grid(row=1, column=0, padx=(5,10))

milk_viewer_button = Button(coffee_frame, text='Milk Usage Viewer', width=12, command=viewer)
milk_viewer_button.grid(row=2, column=0, padx=(5,10))



# setup_button2 = Button(root, text='Cashier/Baker', width=12, command=lambda: setup_options(2))
# setup_button3 = Button(root, text='Public Holidays', width=12, command=lambda: setup_options(3))
# setup_button4 = Button(root, text='Rosters', width=12, command=lambda: setup_options(4))
# setup_button5 = Button(root, text='Open Templates', width=12, command=lambda: setup_options(9))
# setup_button6 = Button(root, text='Open Uniclox', width=12, command=lambda: setup_options(6))

# BIND WIDGETS
# Setup Buttons



# setup_button2.grid(row=1, column=1, padx=(0,10))
# setup_button3.grid(row=1, column=2, padx=(0,10))
# setup_button4.grid(row=1, column=3, padx=(0,5))
# setup_button5.grid(row=2, column=0, columnspan=2 ,sticky=W+E, padx=(5,5) ,pady=(10,10))
# setup_button6.grid(row=2, column=2, columnspan=2 ,sticky=W+E, padx=(5,5) ,pady=(10,10))

# ROOT WINDOW CONFIG
root.title('Weekly Stock Takes')
# root.iconbitmap('icons/smoking.ico')
root.geometry('440x490')
# root.columnconfigure(0, weight=1)

# RUN WINDOW
root.mainloop()