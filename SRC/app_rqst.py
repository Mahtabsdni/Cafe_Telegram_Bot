import requests

URL = "http://127.0.0.1:8000"

session = requests.Session()
session.trust_env = False

def get_all():
    url = f"{URL}/getall"
    
    response = session.get(url)
    
    if response.status_code == 200:
        return response.json()["products"]
    else:
        return "Error"


def get_product_by_id(id):
    url = f"{URL}/get-product/{id}"
    response = session.get(url)

    if response.status_code == 200:
        return response.json()["product"]
    else:
        return "Error"


def search_product(name):
    url = f"{URL}/search/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()["products"]
    else:
        return "Error"