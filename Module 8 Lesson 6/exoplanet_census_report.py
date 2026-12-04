#Importing
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Title
print("="*50)
print("Exoplanet Census Report")
print("="*50)

#Loading data
df = pd.read_csv("exoplanets.csv")
print(f"Loaded {df.shape[0]} planets x {df.shape[1]} columns")
print(df.head())

#Cleaning empty cells
missing = df.isnull().sum()
print("\nMissing cells:\n", missing[missing > 0])
sized = df.dropna(subset=['pl_rade'])
print(f"Dropped {len(df) - len(sized)} planets with missing radius data")

#Radius statistics
radius = sized['pl_rade'].values
typical = np.median(radius)
print(f"\nRadius: mean {radius.mean():.2f}, median {typical:.2f}, Earth radii")

full_years = df[df["disc_year"] <= 2025]
per_year = full_years.groupby("disc_year").size()
years, counts = per_year.index.values, per_year.values
slope_all, start_all = np.polyfit(years, counts, 1)
peak_year = per_year.idxmax()
keep = years != peak_year
slope_no, start_no = np.polyfit(years[keep], counts[keep], 1)
print(f"\nPeak year {peak_year}: {per_year.max()} planets")
print(f"Trend: {slope_all:+.1f} a year, and {slope_no:+.1f} without {peak_year}")

#Dashboard
by_method = df["discoverymethod"].value_counts()
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
axes[0].hist(radius, bins=np.logspace(-0.5, 2, 40), color="steelblue")
axes[0].set_xscale("log")
axes[0].axvline(typical, color="red", linestyle="--", label="Median")
axes[0].axvline(radius.mean(), color="orange", linestyle="--", label="Mean")
axes[0].set_title("How big are exoplanets?")
axes[0].legend()
axes[1].bar(by_method.head(4).index, by_method.head(4).values, color="seagreen")
axes[1].set_title("Most common discovery methods")
axes[2].plot(years, counts, color="steelblue", label="Discoveries")
axes[2].plot(years, slope_all * years + start_all, "r--", label="Trend (all years)")
axes[2].plot(years, slope_no * years + start_no, "g--", label="Trend (no peak year")
axes[2].set_title("Exoplanet discoveries over time")
axes[2].legend()
plt.tight_layout()
plt.savefig("exoplanet_dashboard.png", dpi=150)
plt.show()

top_share = by_method.iloc[0] / len(df) * 100
print("Headlines")
print(f"A typical exoplanet is {typical:.1f} Earth radii.")
print(f" {top_share:.0f}% of exoplanets were discovered by {by_method.index[0]}.")
print(f"Exoplanet discoveries are increasing at a rate of {slope_all:.1f} planets per year.")
print("Limit: big planets close to their star are easier to find, so the census is biased.")