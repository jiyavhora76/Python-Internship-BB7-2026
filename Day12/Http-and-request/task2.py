
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        print("Request Successful!")
        print("Response:", response.json())
    else:
        print("Error:", response.status_code)

except requests.exceptions.ConnectionError:
    print("Connection Error! Check your internet connection.")

except requests.exceptions.Timeout:
    print("Request Timed Out!")
