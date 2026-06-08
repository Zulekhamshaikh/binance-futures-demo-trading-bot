from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

def get_client():

    client = Client(
        API_KEY,
        SECRET_KEY
    )

    # Binance Demo Futures endpoint
    client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"

    return client