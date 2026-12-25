import requests

url = "https://api.github.com/search/repositories"

params = {
    "q": "org:google",
    "sort": "stars",
    "order": "desc",
    "per_page": 3
}

headers = {
    "Accept": "application/vnd.github+json"
}

response = requests.get(url, params=params, headers=headers)

if response.status_code == 200:
    data = response.json()

    print("Top 3 Google Repositories")
    print("-------------------------")

    for repo in data["items"]:
        print("Name:", repo["name"])
        print("Description:", repo["description"])
        print("Stars:", repo["stargazers_count"])
        print("Language:", repo["language"])
        print("-------------------------")

    print("Remaining Rate Limit:", response.headers.get("X-RateLimit-Remaining"))

else:
    print("Request failed:", response.status_code)
    print(response.text)
    