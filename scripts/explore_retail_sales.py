import os
import sys

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ["EIA_API_KEY"]

retail_sales_url = "https://api.eia.gov/v2/electricity/retail-sales/data/"

params = {
    "api_key": api_key,
    "frequency": "monthly",
    "data[]": "price",
    "facets[stateid][]": "CA",
    "facets[sectorid][]": "RES",
    "sort[0][column]": "period",
    "sort[0][direction]": "desc",
}

response = requests.get(retail_sales_url, params=params, timeout=30)

if response.status_code != 200:
    print("Request failed with status", response.status_code)
    print(response.text)
    sys.exit(1)

response_json = response.json()

print("Warnings:", response_json.get("warnings"))
print("Total rows:", response_json["response"]["total"])


ca_prices = pd.DataFrame(response_json["response"]["data"])
print("Rows returned:", len(ca_prices))
print()
print(ca_prices.head(3))
print()
print(ca_prices.tail(3))