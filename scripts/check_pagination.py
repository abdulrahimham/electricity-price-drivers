import os

import pandas as pd
from dotenv import load_dotenv

from electricity_price_drivers.eia_api import get_all_eia_rows

load_dotenv()
api_key = os.environ["EIA_API_KEY"]

params = {
    "frequency": "monthly",
    "data[]": "price",
    "facets[sectorid][]": "RES",
    "sort[0][column]": "period",
    "sort[0][direction]": "asc",
    "sort[1][column]": "stateid",
    "sort[1][direction]": "asc",
}

rows = get_all_eia_rows("electricity/retail-sales", params, api_key)
retail_prices = pd.DataFrame(rows)

places = retail_prices[["stateid", "stateDescription"]].drop_duplicates().sort_values("stateid")

print("Number of places:", len(places))
print(places.to_string(index=False))