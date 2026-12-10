import requests

EIA_BASE_URL = "https://api.eia.gov/v2"
MAX_ROWS_PER_REQUEST = 5000


def get_all_eia_rows(route, params, api_key):
    all_rows = []
    offset = 0

    while True:
        request_params = params.copy()
        request_params["api_key"] = api_key
        request_params["offset"] = offset
        request_params["length"] = MAX_ROWS_PER_REQUEST

        url = f"{EIA_BASE_URL}/{route}/data/"
        response = requests.get(url, params=request_params, timeout=60)

        if response.status_code != 200:
            raise RuntimeError(f"EIA request to {route} failed with status {response.status_code}: {response.text[:500]}")

        response_body = response.json()["response"]
        page_rows = response_body["data"]
        total_rows = int(response_body["total"])

        all_rows.extend(page_rows)
        offset += len(page_rows)
        print(f"Got {len(all_rows)} of {total_rows} rows from {route}")

        if len(page_rows) == 0 or offset >= total_rows:
            break

    if len(all_rows) != total_rows:
        raise RuntimeError(f"Expected {total_rows} rows from {route} but got {len(all_rows)}")

    return all_rows