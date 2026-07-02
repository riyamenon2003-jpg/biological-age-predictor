import pandas as pd
import urllib.request
import os

# NHANES 2017-2018 cycle files we need (corrected URLs)
files = {
    "demographics": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.xpt",
    "biochemistry": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.xpt",
    "cbc": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/CBC_J.xpt",
    "crp": "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/HSCRP_J.xpt",
}

# Create a folder to store the raw downloaded files
os.makedirs("data", exist_ok=True)

# Download each file
for name, url in files.items():
    local_path = f"data/{name}.xpt"
    print(f"Downloading {name}...")
    urllib.request.urlretrieve(url, local_path)
    print(f"Saved to {local_path}")

print("\nAll files downloaded! Let's peek at one of them.")

# Load the demographics file to make sure it worked
demo = pd.read_sas("data/demographics.xpt", format="xport")
print(demo.head())
print(f"\nDemographics file shape: {demo.shape}")
