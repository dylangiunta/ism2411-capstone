# ISM2411 Capstone - Ticket Sales Analysis
# Author : Dylan Giunta 
# Date : 12/5/26
# Business Questions 
# 1. Which event type generates the most revenue? 
# 2. How does revenue change over the course of the year? 
# 3. Which sales channel generates the most revenue? 

# AI Disclosure 
# Yes, I did use AI to help me complete this assignment. I used it to help me fix my graph, because one of them had the top of the y axis in scientific notation. 
# AI also helped me understand some error outputs that I encountered, with certain key errors because I simply had forgot to edit the template to match my code. 
# That is how I used AI on this assignment. 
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

# Exclude returns (negative ticket_price)
df = df[df["ticket_price"] >= 0]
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
df["revenue"] = df["ticket_price"] * df["tickets"].round(2)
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
# Creating a bar graph showing total revenue for the year by event type 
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

top_event = revenue_by_event.idxmax()
top_revenue = revenue_by_event.max()

print(f"\nBusiness Question 1 Answer: {top_event} generated the most revenue at ${top_revenue:,.2f}.")

# Finding - Concert events generated approximately $1.26 million in revenue, which is more than three times more than Hockey events ($400,000) and more than seven times more than Family Show events ($170,000).  


# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# How does revenue change over time? 
monthly_revenue = df.groupby("month")["revenue"].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)
# Creating a line plot to show the trend in revenue from month to month 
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

best_month = monthly_revenue.idxmax()
best_month_revenue = monthly_revenue.max()

print(f"\nBusiness Question 2 Answer: Month {best_month} generated the highest revenue at ${best_month_revenue:,.2f}.")

# Finding - Months 4, 6, 7 and 9 were the strongest-performing months, each generating around $245,000 or more in revenue, while Months 3, 8, 10, 11 and 12 remained below $200,000.  
 
# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Which sales channel generates the most revenue? 
channel_revenue = df.groupby("sales_channel")["revenue"].sum()

print("\nRevenue by Sales Channel:")
print(channel_revenue.sort_values(ascending=False)) 

channel_revenue = channel_revenue.sort_values(ascending=False)
# Creating another bar plot to show the different ways tickets were purchased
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

top_channel = channel_revenue.idxmax()
top_channel_revenue = channel_revenue.max()

print(f"\nBusiness Question 3 Answer: {top_channel} generated the most revenue at ${top_channel_revenue:,.2f}.")
# Finding - The Website and Mobile App channels combined generated approximately $1.67 million in revenue, accounting for nearly double the revenue than  Reseller and Box Office channels combined for ($870,000).  

channel_counts = df.groupby("sales_channel").size().sort_values(ascending=False)

print("\nTransactions by Sales Channel:")
print(channel_counts.to_frame(name="Transaction Count"))

plt.figure(figsize=(8, 5))
channel_counts.plot(kind="bar")
plt.title("Number of Transactions by Sales Channel")
plt.xlabel("Sales Channel")
plt.ylabel("Transaction Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/transactions_by_channel.png", dpi=150)
plt.show()

most_used_channel = channel_counts.idxmax()
most_transactions = channel_counts.max()

print(f"\nBusiness Question 3 Answer: {most_used_channel} processed the most transactions with {most_transactions:,} purchases.")

df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")
