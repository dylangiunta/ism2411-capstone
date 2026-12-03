# ISM2411 Capstone - Ticket Sales Analysis
# Author : Dylan Giunta 
# Date : 12/x/26
# Business Questions 
# 
# 
#

# AI Disclosure 

# Beginning the script, using the Quick Start code 
import pandas as pd 
import matplotlib as plt
import seaborn as sns 
# Beginning, Quick start
df = pd.read_csv("data/capstone_ticket_sales.csv")   
print(df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe()) 

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Drop rows missing essential identifiers
# Reason: cannot attribute revenue without an order date
df = df.dropna(subset=["order_date"]) 

# Parse order_date — coerce bad dates to NaT
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Fix unit_price: strip "$" and ",", convert to float
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)




