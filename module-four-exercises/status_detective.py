import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def check_status(method, url, data=None):
    """Send one API request and return a formatted status report."""
    try:
        response = requests.request(method, url, json=data, timeout=10)
        status = response.status_code

        if 200 <= status < 300:
            category = "Success"
            if method == "POST":
                description = "Request succeeded - creation was simulated"
            elif method == "DELETE":
                description = "Request succeeded - deletion was simulated"
            else:
                description = "Request succeeded - resource returned"

        elif 400 <= status < 500:
            category = "Client Error"
            if status == 404:
                description = "Resource or endpoint not found"
            else:
                description = "The request could not be completed"

        elif 500 <= status < 600:
            category = "Server Error"
            description = "The server could not complete the request"

        else:
            category = "Other"
            description = "Unexpected HTTP response"

        return (f"{method} {url.replace(BASE_URL, '')}\n"
                f"  Status: {status} ({category})\n"
                f"  Description: {description}")

    except requests.RequestException as error:
        return (f"{method} {url.replace(BASE_URL, '')}\n"
                "  Status: No response (Connection Error)\n"
                f"  Description: {error}")


post_data = {
    "title": "API Status Test",
    "body": "Testing a POST request",
    "userId": 1
}

# Run the six tests in the same order as the assignment.

print(check_status("GET", BASE_URL + "/posts/1"))
print()

print(check_status("GET", BASE_URL + "/posts/99999"))
print()

print(check_status("POST", BASE_URL + "/posts", post_data))
print()

print(check_status("DELETE", BASE_URL + "/posts/1"))
print()

print(check_status("GET", BASE_URL + "/invalidendpoint"))
print()

print(check_status("GET", BASE_URL + "/users/1/todos"))