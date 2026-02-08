from tkinter import *
from coffee.milk_use import milk_usage
from coffee.bean_coffee import bean_coffee
from coffee.lavazza_coffee import lavazza_coffee
from coffee.sugar_coffee import sugar_coffee 
from viewer.milk_viewer import viewer
from viewer.bean_coffee_viewer import viewer as bean_viewer
from viewer.lavazza_coffee_viewer import viewer as lavazza_viewer
from viewer.sugar_coffee_viewer import viewer as sugar_viewer



root = Tk()

# WIDGETS
coffee_frame = LabelFrame(root, text="Coffee")
coffee_frame.pack(fill="x", expand="no", padx=20)


milk_button = Button(coffee_frame, text='Milk Usage', width=12, command=milk_usage)
milk_button.grid(row=1, column=0, padx=(5,10))

milk_viewer_button = Button(coffee_frame, text='Milk Usage Viewer', width=12, command=viewer)
milk_viewer_button.grid(row=2, column=0, padx=(5,10))

bean_coffee_button = Button(coffee_frame, text='Bean Coffee', width=12, command=bean_coffee)
bean_coffee_button.grid(row=3, column=0, padx=(5,10))

bean_viewer_button = Button(coffee_frame, text='Bean Coffee Viewer', width=12, command=bean_viewer)
bean_viewer_button.grid(row=4, column=0, padx=(5,10))

bean_coffee_button = Button(coffee_frame, text='Lavazza Coffee', width=12, command=lavazza_coffee)
bean_coffee_button.grid(row=5, column=0, padx=(5,10))

lavazza_viewer_button = Button(coffee_frame, text='Lavazza Coffee Viewer', width=12, command=lavazza_viewer)
lavazza_viewer_button.grid(row=6, column=0, padx=(5,10))

sugar_coffee_button = Button(coffee_frame, text='Sugar For Coffee', width=12, command=sugar_coffee)
sugar_coffee_button.grid(row=7, column=0, padx=(5,10))

sugar_viewer_button = Button(coffee_frame, text='Sugar Viewer', width=12, command=sugar_viewer)
sugar_viewer_button.grid(row=8, column=0, padx=(5,10))


# ROOT WINDOW CONFIG
root.title('Weekly Stock Takes')
# root.iconbitmap('icons/smoking.ico')
root.geometry('440x490')
# root.columnconfigure(0, weight=1)

# RUN WINDOW
root.mainloop()