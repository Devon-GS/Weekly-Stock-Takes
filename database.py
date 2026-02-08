from dateutil import parser
from datetime import datetime
from datetime import date
import sqlite3
import os
import sys
import csv
import pandas as pd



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

# ################################# TESTING ##########################################################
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

c.execute('''CREATE TABLE IF NOT EXISTS lavazza (
		date TEXT,
		deliveries Text,
		actualCount TEXT,
		coffeeSold TEXT
		)'''
	)

c.execute('''CREATE TABLE IF NOT EXISTS coffeeSugar (
		date TEXT,
		sugarBuy Text,
		sugarHand TEXT,
		sweetnerBuy TEXT,
		sweetnerHand TEXT,
		coffeeSold TEXT
		)'''
	)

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

	c.execute('''CREATE TABLE IF NOT EXISTS lavazza (
		date TEXT,
		deliveries Text,
		actualCount TEXT,
		coffeeSold TEXT
		)'''
	)

	c.execute('''CREATE TABLE IF NOT EXISTS coffeeSugar (
		date TEXT,
		sugarBuy Text,
		sugarHand TEXT,
		sweetnerBuy TEXT,
		sweetnerHand TEXT,
		coffeeSold TEXT
		)'''
	)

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

	coffee = milk()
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

	coffee = bean_coffee()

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
# LAVAZZA COFFEE
# ##############################################################################################

def lavazza_use_db(date, delivery, count):
	coffee = lavazza_coffee()

	con = sqlite3.connect(database_path)
	c = con.cursor()

	c.execute("INSERT INTO lavazza VALUES (:date, :deliveries, :actualCount, :coffeeSold)",
						{
							'date' : date,
							'deliveries' : delivery,
							'actualCount' : count,
							'coffeeSold' : coffee
						})
	
	con.commit()
	con.close()

# ##############################################################################################
# SUGAR FOR COFFEE
# ##############################################################################################

def sugar_use_db(date, sugar_buy, sugar_hand, sweetner_buy, sweetner_hand):
	coffee = coffee_sugar()

	b_sugar = int(sugar_buy) * 4
	h_sugar = int(sugar_hand) / 4
	b_sweetner = int(sweetner_buy) * 1
	h_sweetner = int(sweetner_hand) / 1

	con = sqlite3.connect(database_path)
	c = con.cursor()

	c.execute("INSERT INTO coffeeSugar VALUES (:date, :sugarBuy, :sugarHand, :sweetnerBuy, :sweetnerHand, :coffeeSold)",
						{
							'date' : date,
							'sugarBuy' : b_sugar,
							'sugarHand' : h_sugar,
							'sweetnerBuy' : b_sweetner,
							'sweetnerHand' : h_sweetner,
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

#  ########################################################################
#  IMPORTER - READ IN DATA AND PULL OUT NEEDED INFORNATION
#  ########################################################################

try:
	cwd_list = os.listdir()

	file_names = []
	for x in cwd_list:
		if '.csv' in x:
			file_names.append(x)
	
	if len(file_names) == 0: 
		raise Exception("No .csv files in directory")

	if len(file_names) > 1:
		raise Exception("Too many .csv files in directory")
		
	file = file_names[0]
		
	data = pd.read_csv(file, skip_blank_lines=True, dtype=str, keep_default_na=False)

except UnicodeDecodeError:
	# Find Problem Line
	with open(file, 'r') as f:
		reader = csv.reader(f)

		for row in reader:
			name = row[1]
			if name.strip() == 'DAIRYMAID NESTLÉ ROLO 90ML':
				line_number = reader.line_num
				line_data = row
				line_data[1] = 'DAIRYMAID NESTLE ROLO 90ML'
				new_line_data = ', '.join(line_data) + '\n'

	# Change Problem Line
	with open(file, 'r') as f:
		content = f.readlines()
	
	content[line_number - 1] = new_line_data

	# Write New Line To CSV File 
	with open(file, 'w') as f:
		f.writelines(content)

	# Get Data Into Dataframe
	data = pd.read_csv(file, skip_blank_lines=True, dtype=str, keep_default_na=False)
	 
except Exception as error:
	# print(f'Somthing went wrong: {error}')
	# os.system('pause')
	sys.exit(1)

# Extract columns and strip white space
# coffee_extract = data.iloc[:, [1, 6]].values.tolist()
coffee_extract = data.iloc[:, [1, 3, 6]].values.tolist()

coffee_extracted_list = []
coffee_extracted_list_names = []

for x in coffee_extract:
	name = x[0].strip()
	date = x[1].strip()
	quantity = x[2].strip()
	if name != 'Stock Description':
		if name != '':
			coffee_extracted_list.append([name, date, quantity])
			coffee_extracted_list_names.append(name)

# Remove duplicate
coffee_names_filtered = list(set(coffee_extracted_list_names))

# Create dic and add totals 
coffees = {}

# Make dic from item name
for x in coffee_names_filtered:
	if x !='':
		coffees[x] = 0
		
# Get last date of stocktake
last_date = get_data_db('milkUsage')[-1][0]
		
# If sale with in date add to dic
for x in coffee_extracted_list:
	# Get todays date
	now = datetime.now()
	date_now = now.strftime("%d/%m/%Y")
	
	# Convert dates
	start_date = datetime.strptime(last_date, "%d/%m/%Y").date()
	end_date = datetime.strptime(date_now, "%d/%m/%Y").date()
	sale_date = datetime.strptime(str(x[1]), "%d/%m/%Y").date()

	# print(start_date, sale_date, end_date)
	
	if start_date <= sale_date < end_date:
		coffees[x[0]] += float(x[2])
	

#  ########################################################################
#  FUNCTIONS
#  ########################################################################

# Coffees That Use Milk
def milk():
	coffee_list = ['BEAN COFFEE MACHINE',
					'LAVAZZA AMERI W/MILK 250ML',
					'LAVAZZA AMERICANO W/MILK 3',
					'LAVAZZA CAPPUCCINO 250ML',
					'LAVAZZA CAPPUCCINO 350ML',
					'LAVAZZA HOT CHOCOLATE 350M',
					'LAVAZZA ICED COFFEE 350ML',
					'LAVAZZA ICED COFFEE 250ML',
					'LAVAZZA MOCHACCINO 350ML',  
					'ROOIBOS TEA 350ML',         
					'ROOIBOS TEA 250ML',
					'PANCAKE (FPG)'             
					]

	total_coffees = 0.0

	total_pancakes = 0.0
	
	for name, quantity in coffees.items():
		if name in coffee_list:
			if name == 'PANCAKE (FPG)':
				total_pancakes += quantity
			else:
				total_coffees += quantity

	return total_coffees, total_pancakes

# Coffees For Vending Machine    
def bean_coffee():
	coffee_list = ['BEAN COFFEE MACHINE']
	 
	total_coffees = 0.0

	for name, quantity in coffees.items():
		if name in coffee_list:
			total_coffees += quantity
			
	return total_coffees

# Fresh Made Coffees
def lavazza_coffee():
	coffee_list = ['LAVAZZA AMERI W/MILK 250ML',
					'LAVAZZA AMERICANO 250ML',
					'LAVAZZA AMERICANO 350ML',
					'LAVAZZA AMERICANO W/MILK 3',
					'LAVAZZA CAPPUCCINO 250ML',
					'LAVAZZA CAPPUCCINO 350ML',
					'LAVAZZA ESPRESSO',
					'LAVAZZA ICED COFFEE 350ML',
					'LAVAZZA ICED COFFEE 250ML',
					'LAVAZZA MOCHACCINO 350ML'
					]
	 
	total_coffees = 0.0

	for name, quantity in coffees.items():
		if name in coffee_list:
			total_coffees += quantity

	return total_coffees

# All Coffees For Sugar Use
def coffee_sugar():
	coffee_list = ['BEAN COFFEE MACHINE',
					'LAVAZZA AMERI W/MILK 250ML',
					'LAVAZZA AMERICANO 250ML',
					'LAVAZZA AMERICANO 350ML',
					'LAVAZZA AMERICANO W/MILK 3',
					'LAVAZZA CAPPUCCINO 250ML',
					'LAVAZZA CAPPUCCINO 350ML',
					'LAVAZZA ESPRESSO',
					'LAVAZZA HOT CHOCOLATE 350M',
					'LAVAZZA MOCHACCINO 350ML',
					'LAVAZZA ICED COFFEE 350ML',
					'LAVAZZA ICED COFFEE 250ML',
					'ROOIBOS TEA 350ML',
					'ROOIBOS TEA 350ML',
				 ]
	 
	total_coffees = 0.0

	for name, quantity in coffees.items():
		if name in coffee_list:
			total_coffees += quantity

	return total_coffees