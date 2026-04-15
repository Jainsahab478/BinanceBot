from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    
        
    api_key = os.getenv("APIKEY")
    secret = os.getenv("SECRET")

    client = Client(api_key, secret)
    
    
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client