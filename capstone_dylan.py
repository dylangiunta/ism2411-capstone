# ISM2411 Capstone - Ticket Sales Analysis
# Author : Dylan Giunta 
# Date : 12/x/26
# Business Questions 
# 1. Which event type generates the most revenue? 
# 2. How does revenue change over the course of the year? 
# 3. Which sales channel generates the most revenue? 

# AI Disclosure 

# Beginning the script, using the Quick Start code 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns 
 # ── 1. LOAD ───────────────────────────────────────────────────
df = pd.read_csv("data/capstone_ticket_sales.csv")   
print(df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe()) 
# ── 2. CLEAN ──────────────────────────────────────────────────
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
# ── 3. DERIVED COLUMNS ────────────────────────────────────────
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
plt.ylabel("Revenue ($)")
plt.yticks(range(0, 1300000, 100000))
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.savefig("charts/revenue_by_event_type.png", dpi=150)
plt.show()

# Finding - Event type Concert generated approximately $1.19 million in revenue, which represents about 47% of total revenue.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# How does revenue change over time? 
monthly_revenue = df.groupby("month")["revenue"].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)

plt.figure(figsize=(8,5))

plt.plot(monthly_revenue.index, monthly_revenue.values, marker = "o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/monthly_revenue.png", dpi= 150)
plt.show()

# Finding - Month 8 generated approximately $125,000 in revenue, representing a decline of nearly 50% compared to Month 7's revenue of approximately $248,000.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Which sales channel generates the most revenue? 
channel_revenue = df.groupby("sales_channel")["revenue"].sum()

print("\nRevenue by Sales Channel:")
print(channel_revenue.sort_values(ascending=False)) 

channel_revenue = channel_revenue.sort_values(ascending=False)

plt.figure(figsize=(8,5))
plt.bar(channel_revenue.index, channel_revenue.values, color = "lightgreen")
plt.title("Revenue by Sales Channel")
plt.xlabel("Sales Channel")
plt.ylabel("Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/sales_channel_revenue.png", dpi = 150)
plt.show()

# Finding - Website generated approximately $870,000 in revenue, which represents about 35% of total revenue and exceeds Box Office revenue by roughly 130%.

df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")