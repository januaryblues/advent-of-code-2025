import os

import pandas as pd
import requests


def get_input_data(year, day, dtype=str):
    SESSION = os.environ["AOC_SESSION"]  # export this in your shell

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    resp = requests.get(url, cookies={"session": SESSION})
    resp.raise_for_status()

    lines = resp.text.strip().splitlines()
    return pd.Series(lines, dtype=dtype)
