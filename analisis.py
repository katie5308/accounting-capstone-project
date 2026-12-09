
import pandas as pd
import matplotlib.pyplot as plt

# Load the accounting dataset
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "data" / "capstone_accounting.csv")

# Convert invoice amounts from text into numbers
df["Amount"] = (
    df["Amount"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Check for missing department information
print("Missing departments:", df["Department"].isna().sum())

# Calculate total spending for each department
department_spending = (
    df.groupby("Department")["Amount"]
    .sum()
    .sort_values(ascending=False)
)

# Display the results
print("\nTotal Spending by Department:")
print(department_spending)


# Create a bar chart of department spending
plt.figure(figsize=(10, 6))

department_spending.plot(
    kind="bar",
    color="steelblue"
)

plt.title("Total Spending by Department")
plt.xlabel("Department")
plt.ylabel("Total Spending ($)")
plt.xticks(rotation=45, ha="right")
plt.ticklabel_format(axis="y", style="plain")
plt.tight_layout()
# Create the charts folder if it doesn't exist
(Path(__file__).parent / "charts").mkdir(exist_ok=True)
# Save the chart
plt.savefig(Path(__file__).parent / "charts" / "department_spending.png", dpi=300)

# Display the chart
plt.show()




# Prepare dates for monthly spending analysis
df["Invoice Date"] = pd.to_datetime(
    df["Invoice Date"], errors="coerce"
)

# Exclude records without a usable date, amount, or department
monthly_data = df.dropna(
    subset=["Invoice Date", "Amount", "Department"]
).copy()

# Calculate monthly spending for each department
monthly_spending = (
    monthly_data
    .groupby([
        pd.Grouper(key="Invoice Date", freq="MS"),
        "Department"
    ])["Amount"]
    .sum()
    .unstack()
)

# Create a line chart
plt.figure(figsize=(12, 6))
monthly_spending.plot(marker="o", figsize=(12, 6))

plt.title("Monthly Spending by Department")
plt.xlabel("Month")
plt.ylabel("Total Spending ($)")
plt.xticks(rotation=45)
plt.legend(title="Department")
plt.tight_layout()

# Save the chart
plt.savefig(
    "C:/Users/katie/Downloads/monthly_department_spending.png",
    dpi=300
)

plt.show()



# Calculate the average invoice amount for each department
average_invoice = (
    df.dropna(subset=["Department", "Amount"])
    .groupby("Department")["Amount"]
    .mean()
    .sort_values(ascending=False)
)

# Display the results
print("\nAverage Invoice Amount by Department:")
print(average_invoice.round(2))

# Create a bar chart
plt.figure(figsize=(10, 6))
average_invoice.plot(kind="bar", color="steelblue")

plt.title("Average Invoice Amount by Department")
plt.xlabel("Department")
plt.ylabel("Average Invoice Amount ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save the chart
plt.savefig(
  Path(__file__).parent / "charts" / "average_invoice_by_department.png",
    dpi=300
)

plt.show()

