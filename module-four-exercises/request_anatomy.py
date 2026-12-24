import requests
import json


def show_info(response):
    print("\n----------------------------------------")

    print("Method:", response.request.method)
    print("URL:", response.request.url)

    print("\nRequest Headers:")
    for key, value in response.request.headers.items():
        print(key, ":", value)

    print("\nRequest Body:")
    if response.request.body:
        print(response.request.body)
    else:
        print("No body")

    print("\nStatus Code:", response.status_code)
    print("Reason:", response.reason)

    print("\nResponse Headers:")
    print("Content-Type:", response.headers.get("Content-Type"))
    print("Content-Length:", response.headers.get("Content-Length", "Not provided"))

    print("\nResponse Body:")
    try:
        print(json.dumps(response.json(), indent=4))
    except ValueError:
        print(response.text)

    print("\nTime:", round(response.elapsed.total_seconds() * 1000, 2), "ms")

    print("----------------------------------------")


# GET request to get a user
print("\nGET REQUEST")

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)

show_info(response)


# POST request to create a post
print("\nPOST REQUEST")

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "My First Post",
    "body": "This is my API assignment",
    "userId": 1
}

response = requests.post(url, json=data)

show_info(response)


# PATCH request to change a title
print("\nPATCH REQUEST")

url = "https://jsonplaceholder.typicode.com/posts/1"

data = {
    "title": "My Updated Title"
}

response = requests.patch(url, json=data)

show_info(response)