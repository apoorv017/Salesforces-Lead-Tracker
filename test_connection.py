import os
import requests
from dotenv import load_dotenv
from simple_salesforce import Salesforce

load_dotenv()

def get_access_token():
    url = f"{os.getenv('SF_DOMAIN')}/services/oauth2/token"
    response = requests.post(url, data={
        "grant_type": "client_credentials",
        "client_id": os.getenv("SF_CLIENT_ID"),
        "client_secret": os.getenv("SF_CLIENT_SECRET")
    })
    response.raise_for_status()
    return response.json()

token_data = get_access_token()
sf = Salesforce(
    instance_url=token_data["instance_url"],
    session_id=token_data["access_token"]
)

results = sf.query("SELECT Id, Name, Company, Email, Status FROM Lead LIMIT 5")
for lead in results["records"]:
    print(lead["Name"], "-", lead["Company"], "-", lead["Status"])