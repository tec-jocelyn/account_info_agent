# tools.py
import requests
from config import OPEN_API_BASE, OPEN_API_TOKEN


HEADERS = {
    "Authorization": f"Bearer {OPEN_API_TOKEN}",
    "Content-Type": "application/json"
}


def get_ad_account_base_info(account_id: str):
    resp = requests.post(
        f"{OPEN_API_BASE}/ad/account/base_info",
        headers=HEADERS,
        json={"account_id": account_id},
        timeout=5
    )
    return resp.json()


def get_ad_account_balance(account_id: str):
    resp = requests.post(
        f"{OPEN_API_BASE}/ad/account/balance",
        headers=HEADERS,
        json={"account_id": account_id},
        timeout=5
    )
    return resp.json()


def get_ad_account_spend(account_id: str, start_date: str, end_date: str):
    resp = requests.post(
        f"{OPEN_API_BASE}/ad/account/spend",
        headers=HEADERS,
        json={
            "account_id": account_id,
            "start_date": start_date,
            "end_date": end_date
        },
        timeout=5
    )
    return resp.json()
