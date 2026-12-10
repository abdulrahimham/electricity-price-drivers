import os

from dotenv import load_dotenv

from electricity_price_drivers.database import save_raw_table
from electricity_price_drivers.eia_api import get_all_eia_rows


def main():
    load_dotenv()
    api_key = os.environ["EIA_API_KEY"]

    retail_sales_params = {
        "frequency": "monthly",
        "data[0]": "price",
        "data[1]": "sales",
        "sort[0][column]": "period",
        "sort[0][direction]": "asc",
        "sort[1][column]": "stateid",
        "sort[1][direction]": "asc",
        "sort[2][column]": "sectorid",
        "sort[2][direction]": "asc",
    }

    retail_sales_rows = get_all_eia_rows("electricity/retail-sales", retail_sales_params, api_key)
    save_raw_table(retail_sales_rows, "eia_retail_sales")


if __name__ == "__main__":
    main()