import os
import requests
from dotenv import load_dotenv
from simple_salesforce import Salesforce

load_dotenv()

def get_access_token():
    url = f"{os.getenv('SF_DOMAIN')}/services/oauth2/token"

    response = requests.post(
        url,
        data={
            "grant_type": "client_credentials",
            "client_id": os.getenv("SF_CLIENT_ID"),
            "client_secret": os.getenv("SF_CLIENT_SECRET"),
        },
    )

    response.raise_for_status()
    return response.json()


def get_sf_connection():
    token_data = get_access_token()

    return Salesforce(
        instance_url=token_data["instance_url"],
        session_id=token_data["access_token"],
    )


def get_leads():
    sf = get_sf_connection()

    results = sf.query(
        """
        SELECT Id, Name, Company, Email, Status
        FROM Lead
        ORDER BY CreatedDate DESC
        LIMIT 20
        """
    )

    return results["records"]


def create_lead(last_name, company, email):
    sf = get_sf_connection()

    sf.Lead.create(
        {
            "LastName": last_name,
            "Company": company,
            "Email": email,
        }
    )