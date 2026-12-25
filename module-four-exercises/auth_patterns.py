import requests


# Test an endpoint that requires authentication
url1 = "https://api.github.com/user"

response1 = requests.get(url1)

print("Request without authentication:")
print("Status Code:", response1.status_code)


# Test a public endpoint
url2 = "https://api.github.com/users/octocat"

response2 = requests.get(url2)

print("\nPublic endpoint request:")
print("Status Code:", response2.status_code)


# Function to create authentication headers
def create_auth_headers(api_key, auth_type):

    if auth_type == "bearer":
        return {"Authorization": "Bearer " + api_key}

    elif auth_type == "api-key":
        return {"X-API-Key": api_key}

    else:
        return {}


# Test the function
print("\nBearer Authentication:")
print(create_auth_headers("test123", "bearer"))

print("\nAPI Key Authentication:")
print(create_auth_headers("test123", "api-key"))