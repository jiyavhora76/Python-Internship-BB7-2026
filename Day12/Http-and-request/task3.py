import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url)

    if response.status_code == 200:
        print("Website is Online")
        print("Status Code:", response.status_code)
    else:
        print("Website is Offline")

except requests.exceptions.RequestException:
    print("Connection Error!")