import requests

def client_req():
    request = requests.post(f"http://127.0.0.1:8000/sum",json=[1,23,4])

    body = request.json()
    return body


print(client_req())
