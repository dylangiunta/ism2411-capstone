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
import matplotlib.pyplot as plt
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
df = df.dropna(subset=["purchase_date"]) 

# Parse order_date — coerce bad dates to NaT
df["purchase_date"] = pd.to_datetime(df["purchase_date"], errors="coerce")

# Fix unit_price: strip "$" and ",", convert to float
df["ticket_price"] = df["ticket_price"].str.replace("$", "", regex=False)
df["ticket_price"] = df["ticket_price"].str.replace(",", "", regex=False).astype(float)

# Exclude returns (negative unit_price)
# Reason: question focuses on forward sales; returns analyzed separately
df = df[df["tickets"] >= 0]

# Remove impossible values that describe() reveals
# Reason: a quantity of 9999 is a placeholder someone typed, not a real order
df = df[df["tickets"] != 9999]

# Fill missing quantity_sold with median (low %, aggregate impact minimal)
df["tickets"] = df["tickets"].fillna(df["tickets"].median())

# Fix category typos: case and spaces first, then the misspellings
# that value_counts() shows
df["event_type"] = df["event_type"].str.strip().str.title()
df["event_type"] = df["event_type"].replace(
    {"Concrt": "Concert", "Family  Show": "Family Show"}
)
print(df["event_type"].value_counts(dropna=False))

# Remove duplicates
df = df.drop_duplicates()
print("Clean shape:", df.shape)

df["revenue"] = df["ticket_price"] * df["tickets"]
df["month"] = df["purchase_date"].dt.month
df["quarter"] = df["purchase_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):")
print(df.describe())
print("\nRevenue by event type:")
print(df.groupby("event_type")["revenue"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which event type generates the most revenue? 
# Basically same code as above, but just wrote again for business question
revenue_by_event = df.groupby("event_type")["revenue"].sum().sort_values(ascending=False)
print(revenue_by_event)

revenue_by_event = df.groupby("event_type")["revenue"].sum()

plt.figure(figsize=(8, 5))
plt.bar(revenue_by_event.index, revenue_by_event.values, color = "skyblue")
plt.title("Revenue by Event Type")
plt.xlabel("Event Type")
plt.ylabel("Revenue ($) Thousands")
plt.yticks(range(0, 1300000, 100000))
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.savefig("charts/revenue_by_event_type.png", dpi=150)
plt.show()

