from dateutil import parser
import importer
import sqlite3
import os
import sys


# Init Database
# ##############################################################################################
# GET DATABASE LOCATION
# ##############################################################################################

def get_db_path(db_filename):
	"""
	Returns the path to the database.
	- If Frozen (EXE): Returns path inside the _internal folder.
	- If Live (Dev): Returns path in the project folder.
	"""
	if getattr(sys, 'frozen', False):
		# sys._MEIPASS points to the _internal folder in --onedir mode
		base_path = sys._MEIPASS
	else:
		# We are running as a normal Python script
		base_path = os.path.dirname(os.path.abspath(__file__))
		
	return os.path.join(base_path, db_filename)

# ###########################################################################################
database_path = get_db_path('stocktakes.db')
con = sqlite3.connect(database_path)
c = con.cursor()

# Milk usage
c.execute('''CREATE TABLE IF NOT EXISTS milkUsage (
		date TEXT,
		twoLiter TEXT,
		oneLiter TEXT,
		fiveMil TEXT,
		coffeeSold TEXT,
		usage TEXT		   
		)'''
	)

c.execute('''CREATE TABLE IF NOT EXISTS coffeeBean (
		date TEXT,
		americano Text,
		cafeCreme TEXT,
		cafeLatte TEXT,
		cappuccino TEXT,
		flatWhite TEXT,
		total TEXT,
		coffeeSold TEXT
		)'''
	)

# c.execute('''CREATE TABLE IF NOT EXISTS sickLeave (
# 		ID TEXT,
# 		firstName Text,
# 		leaveTaken INTEGER,
# 		leaveStart TEXT,
# 		leaveEnd TEXT,
# 		comment TEXT,
# 		FOREIGN KEY (ID) REFERENCES employees (ID)
# 		ON DELETE CASCADE
# 		)'''
# 	)

con.commit()
con.close()
# ###########################################################################################


# ##############################################################################################
# INITIALIZE DATABASE
# ##############################################################################################

# Get database path
database_path = get_db_path('stocktakes.db')

if not os.path.exists(database_path):
	con = sqlite3.connect(database_path)
	c = con.cursor()

	# Milk usage
	c.execute('''CREATE TABLE IF NOT EXISTS milkUsage (
			date TEXT,
			twoLiter TEXT,
			oneLiter TEXT,
			fiveMil TEXT,
			coffeeSold TEXT,
		    usage TEXT		   
			)'''
		)

	c.execute('''CREATE TABLE IF NOT EXISTS coffeeBean (
			date TEXT,
			americano Text,
			cafeCreme TEXT,
			cafeLatte TEXT,
			cappuccino TEXT,
			flatWhite TEXT,
			flatWhite TEXT,
		    total TEXT,
		    coffeeSold TEXT
			)'''
		)

	# c.execute('''CREATE TABLE IF NOT EXISTS sickLeave (
	# 		ID TEXT,
	# 		firstName Text,
	# 		leaveTaken INTEGER,
	# 		leaveStart TEXT,
	# 		leaveEnd TEXT,
	# 		comment TEXT,
	# 		FOREIGN KEY (ID) REFERENCES employees (ID)
	# 		ON DELETE CASCADE
	# 		)'''
	# 	)

	con.commit()
	con.close()

# ##############################################################################################
# DATABSE FUNCTIONS
# ##############################################################################################
# ##############################################################################################
# MILK USAGE
# ##############################################################################################

def milk_use_db(date, milk_two, milk_one, milk_five):
	f_date = str(parser.parse(date, dayfirst=True).strftime('%d/%m/%Y'))
	t_milk = int(milk_two) * 2000
	o_milk = int(milk_one) * 1000
	f_milk =  int(milk_five) * 500

	coffee = importer.milk()
	total_coffee = coffee[0] + coffee[1]
	usage = float(t_milk + o_milk + f_milk) / (total_coffee)

	con = sqlite3.connect(database_path)
	c = con.cursor()

	c.execute("INSERT INTO coffeeBean VALUES (:date, :twoLiter, :oneLiter, :fiveMil, :coffeeSold, :usage)",
						{
							'date' : f_date,
							'twoLiter' : milk_two,
							'oneLiter' : milk_one,
							'fiveMil' : milk_five,
							'coffeeSold' : total_coffee,
							'usage' : usage
						})
	
	con.commit()
	con.close()


# ##############################################################################################
# BEAN COFFEE
# ##############################################################################################

def bean_use_db(date, ameri, creme, latte, cappu, flat):
	f_date = str(parser.parse(date, dayfirst=True).strftime('%d/%m/%Y'))
	total_coffees = int(ameri) + int(creme) + int(latte) + int(cappu) + int(flat)

	coffee = importer.bean_coffee()

	con = sqlite3.connect(database_path)
	c = con.cursor()

	c.execute("INSERT INTO coffeeBean VALUES (:date, :americano, :cafeCreme, :cafeLatte, :cappuccino, :flatWhite, :total, :coffeeSold)",
						{
							'date' : f_date,
							'americano' : ameri,
							'cafeCreme' : creme,
							'cafeLatte' : latte,
							'cappuccino' : cappu,
							'flatWhite' : flat,
							'total' : total_coffees,
							'coffeeSold' : coffee
						})
	
	con.commit()
	con.close()

# ##############################################################################################
# GET DATA FROM DATABASE
# ##############################################################################################

def get_data_db(table):
	con = sqlite3.connect(database_path)
	c = con.cursor()

	c.execute(f"SELECT * FROM {table}")
	records = c.fetchall()
	
	con.commit()
	con.close()

	return records