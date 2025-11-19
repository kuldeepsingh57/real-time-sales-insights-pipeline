import requests
import pandas as pd

def fetch_sales_data():
    frames = []
    for skip in range(0, 500, 100):
        url = f"https://dummyjson.com/products?limit=100&skip={skip}"
        res = requests.get(url).json()
        df = pd.DataFrame(res["products"])
        frames.append(df)
    return pd.concat(frames, ignore_index=True)

if __name__ == "__main__":
    df = fetch_sales_data()
    df.to_csv("data/raw/sales_raw.csv", index=False)
