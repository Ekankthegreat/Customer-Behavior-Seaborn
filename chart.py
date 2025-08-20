import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Generate synthetic customer data
np.random.seed(42)
n = 100
data = pd.DataFrame({
    "Acquisition_Cost": np.random.uniform(50, 500, n),
    "Lifetime_Value": np.random.uniform(200, 5000, n),
    "Segment": np.random.choice(["High Value", "Medium Value", "Low Value"], n)
})

# Apply Seaborn styling
sns.set_style("whitegrid")
sns.set_context("talk")

# Create scatterplot
plt.figure(figsize=(8, 8))  # 8x8 inches @ 64 dpi = 512x512 pixels
sns.scatterplot(
    data=data,
    x="Acquisition_Cost",
    y="Lifetime_Value",
    hue="Segment",
    palette="Set2",
    s=80,
    edgecolor="black"
)

# Add title and labels
plt.title("Customer Lifetime Value vs Acquisition Cost", fontsize=16)
plt.xlabel("Customer Acquisition Cost ($)", fontsize=12)
plt.ylabel("Customer Lifetime Value ($)", fontsize=12)

# Save chart (512x512 px)
# Save chart (exactly 512x512 px)
plt.savefig("chart.png", dpi=64, bbox_inches=None)
plt.close()

