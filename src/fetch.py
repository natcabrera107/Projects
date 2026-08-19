import requests
import json
from pathlib import Path
from src.config import FRED_API_KEY, BASE_URL_FRED


def fetch_data(endpoint: str, params: dict, save_as: str = None) -> dict:
    """
    Hits a FRED API endpoint and returns the raw JSON response.
    """
    params["api_key"] = FRED_API_KEY
    params["file_type"] = "json"   # FRED defaults to XML unless you set this

    url = f"{BASE_URL_FRED}/{endpoint}"
    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    if save_as:
        out_path = Path("data/raw") / save_as
        out_path.write_text(json.dumps(data, indent=2))

    return data