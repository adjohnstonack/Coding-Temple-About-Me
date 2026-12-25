import requests

# List of API endpoints to check
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://httpbin.org/get"
]

# Go through each URL and check the response headers
for url in urls:
    print("\nChecking:", url)

    try:
        response = requests.get(url, timeout=10)

        print("Status Code:", response.status_code)
        print("Content-Type:", response.headers.get("Content-Type", "Not specified"))
        print("Content-Length:", response.headers.get("Content-Length", "Not specified"))

        # Check for caching headers
        cache_headers = ["Cache-Control", "ETag", "Expires", "Last-Modified"]

        cache_found = False

        for header in cache_headers:
            if header in response.headers:
                cache_found = True

        print("Caching Headers Present:", cache_found)

        # Check for rate limiting headers
        print("Rate Limiting Headers:")

        rate_found = False

        for header, value in response.headers.items():
            if "ratelimit" in header.lower() or "rate-limit" in header.lower():
                print(header, ":", value)
                rate_found = True

        if not rate_found:
            print("None found")

        print("Total Response Headers:", len(response.headers))

    except requests.RequestException as error:
        print("Request failed:", error)


# Send a POST request with custom headers
print("\nSending POST request")

post_url = "https://httpbin.org/post"

# Custom headers
headers = {
    "X-Student-Name": "Adrienne",
    "Content-Type": "application/json"
}

# JSON data to send
data = {
    "student": "Adrienne",
    "assignment": "API Header Inspector",
    "message": "Testing custom headers"
}

try:
    response = requests.post(
        post_url,
        json=data,
        headers=headers,
        timeout=10
    )

    print("POST Status Code:", response.status_code)
    print("POST Response:")

    print(response.text)

except requests.RequestException as error:
    print("POST request failed:", error)