# ================================
# EARTHQUAKE WATCH REPORT
# ================================

# ---------- SETUP (given to you) ----------
import numpy as np
import pandas as pd

URL = "https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/others/earthquakes-9b3d.csv"
df = pd.read_csv(URL)   # every earthquake of magnitude 6 or more, 2000 to 2025 (data: U.S. Geological Survey)
print(f"Loaded {df.shape[0]} earthquakes x {df.shape[1]} columns")

# ---------- PART 1: how complete is the data? ----------
print("\nPART 1: Empty cells")
missing = df.isnull().sum()
percent = missing / len(df) * 100
print(percent[percent > 0].round(1))

# ---------- PART 2: how deep does a typical big quake start? ----------
print("\nPART 2: Depth")
depth = df["depth"].values
print(f"Mean depth: {depth.mean():.1f} km")
print(f"Median depth: {np.median(depth):.1f} km")

# ---------- PART 3: are big quakes becoming more common? ----------
print("\nPART 3: Trend")
per_year = df.groupby("year").size()
years, counts = per_year.index.values, per_year.values
peak_year = per_year.idxmax()
print(f"Busiest year: {peak_year} with {per_year.max()} quakes")
slope_all, start_all = np.polyfit(years, counts, 1)
keep = years != peak_year
slope_no, start_no = np.polyfit(years[keep], counts[keep], 1)
print(f"Trend with all years: {slope_all:+.2f} quakes a year")
print(f"Trend without {peak_year}: {slope_no:+.2f} quakes a year")

# ---------- PART 4: headlines backed by numbers ----------
print("\nPART 4: Headlines")
strongest = df.loc[df["mag"].idxmax()]   # the first quake with the biggest magnitude (two tie at 9.1)
print(f"1. A typical big quake starts {np.median(depth):.0f} km down, not the average {depth.mean():.0f} km.")
word = "more common" if slope_all > 0 else "not more common"
print(f"2. At {slope_all:+.2f} a year, big quakes are {word}.")
print(f"3. The strongest was the {strongest['place']}, magnitude {strongest['mag']}.")
