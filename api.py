from fastapi import FastAPI
import requests

app = FastAPI()

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9"
}

session = requests.Session()
session.get("https://www.nseindia.com", headers=headers)

@app.get("/stock/{symbol}")
def get_stock(symbol: str):

    url = f"https://www.nseindia.com/api/quote-equity?symbol={symbol}"

    r = session.get(url, headers=headers)

    return r.json()


@app.get("/options/{symbol}")
def get_options(symbol: str):

    url = f"https://www.nseindia.com/api/option-chain-indices?symbol={symbol}"

    r = session.get(url, headers=headers)

    return r.json()


@app.get("/indices")
def get_indices():

    url = "https://www.nseindia.com/api/allIndices"

    r = session.get(url, headers=headers)

    return r.json()