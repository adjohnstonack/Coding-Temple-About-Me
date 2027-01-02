"""
Module 4 Project — Part 1: API Exploration
Explore 3 public APIs and document what you find.

Instructions:
- Fill in each TODO section
- Run the script to verify your code works
- Document your findings in comments and print statements
"""

import requests

BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "pokeapi": "https://pokeapi.co/api/v2",
    "restcountries": "https://api.restcountries.com/countries/v5",
}

# ============================================================
# API 1: JSONPlaceholder
# Documentation: https://jsonplaceholder.typicode.com/guide/
# ============================================================

def explore_jsonplaceholder():
    print("\n=== API 1: JSONPlaceholder ===")

    # TODO 1: GET all users
    # Endpoint: GET /users
    # Print each user's name and email
    # Expected: 200 OK, list of 10 users
    # GET retrieves a collection of users
    url = BASE_URLS["jsonplaceholder"] + "/users"

    try:
        response = requests.get(url, timeout=10)

        print("GET", url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 200:
            users = response.json()

            for user in users:
                print(user["name"], "-", user["email"])
        else:
            print("Could not get users.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    # TODO 2: GET posts by a specific user
    # Endpoint: GET /posts?userId=<number>
    # Print the count and first post title
    # Query parameters filter posts by user ID
    url = BASE_URLS["jsonplaceholder"] + "/posts"

    try:
        response = requests.get(url, params={"userId": 1}, timeout=10)

        print("\nGET", response.url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 200:
            posts = response.json()

            print("Number of posts:", len(posts))

            if posts:
                print("First post title:", posts[0]["title"])
        else:
            print("Could not get posts.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    # TODO 3: POST a new post
    # Endpoint: POST /posts
    # Body: {"title": "...", "body": "...", "userId": 1}
    # Print the status code and returned id
    # POST sends data to create a new resource
    url = BASE_URLS["jsonplaceholder"] + "/posts"

    new_post = {
        "title": "Learning REST APIs",
        "body": "I am practicing how to send POST requests with Python.",
        "userId": 1
    }

    try:
        response = requests.post(url, json=new_post, timeout=10)

        print("\nPOST", url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 201:
            post = response.json()
            print("New post ID:", post["id"])
            print("Title:", post["title"])
        else:
            print("Could not create post.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

 # Nested resource: retrieve posts belonging to user 1
    url = BASE_URLS["jsonplaceholder"] + "/users/1/posts"

    try:
        response = requests.get(url, timeout=10)

        print("\nGET", url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 200:
            posts = response.json()

            print("Posts belonging to user 1:", len(posts))

            if posts:
                print("First post:", posts[0]["title"])
        else:
            print("Could not get user's posts.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
# ============================================================
# API 2: PokeAPI
# Documentation: https://pokeapi.co/docs/v2
# ============================================================

def explore_pokeapi():
    print("\n=== API 2: PokeAPI ===")

    # TODO 4: GET a specific Pokémon (try ID 1 = Bulbasaur, or 25 = Pikachu)
    # Endpoint: GET /pokemon/<id>
    # Print: name, height, weight, list of abilities
    # GET retrieves one specific Pokemon by its ID
    url = BASE_URLS["pokeapi"] + "/pokemon/1"

    try:
        response = requests.get(url, timeout=10)

        print("GET", url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 200:
            pokemon = response.json()

            print("Name:", pokemon["name"])
            print("Height:", pokemon["height"])
            print("Weight:", pokemon["weight"])

            print("Abilities:")
            for ability in pokemon["abilities"]:
                print("-", ability["ability"]["name"])
        else:
            print("Could not get Pokemon information.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    # TODO 5: Follow the first type URL from the Pokémon response
    # The URL is at pokemon["types"][0]["type"]["url"]
    # Print: type name, first 5 Pokémon of that type
    # Follow a related resource URL from the Pokemon response
    if response.status_code == 200:
        type_url = pokemon["types"][0]["type"]["url"]

        try:
            type_response = requests.get(type_url, timeout=10)

            print("\nGET", type_url)
            print("Status:", type_response.status_code, type_response.reason)
            print("Content-Type:", type_response.headers.get("Content-Type"))

            if type_response.status_code == 200:
                type_data = type_response.json()

                print("Type:", type_data["name"])
                print("First 5 Pokemon of this type:")

                for item in type_data["pokemon"][:5]:
                    print("-", item["pokemon"]["name"])
            else:
                print("Could not get Pokemon type information.")

        except requests.exceptions.RequestException as error:
            print("Request failed:", error)

    # TODO 6: Document the response structure in a comment below:
    # Top-level keys in the /pokemon response:
    # id - the Pokemon's ID number
    # name - the Pokemon's name
    # height - the Pokemon's height
    # weight - the Pokemon's weight
    # abilities - a list of the Pokemon's abilities
    # types - a list of the Pokemon's types
    # stats - information about the Pokemon's stats
    # moves - a list of moves the Pokemon can learn
    # sprites - links to images of the Pokemon


# ============================================================
# API 3: REST Countries
# Documentation: https://restcountries.com/#endpoints
# ============================================================

def explore_restcountries():
    print("\n=== API 3: REST Countries ===")

    # TODO 7: GET a country by name (try "Japan" or any country you like)
    # Endpoint: GET /name/<country_name>
    # Print: official name, capital, population, region
    # GET retrieves information about a specific country
    url = BASE_URLS["restcountries"] + "/name/Japan"

    try:
        response = requests.get(url, params={"fields": "name,capital,population,region"}, timeout=10)

        print("GET", response.url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 200:
            countries = response.json()
            print("Response data:", countries)

            # print("Official name:", country["name"]["official"])
            # print("Capital:", country["capital"][0])
            # print("Population:", country["population"])
            # print("Region:", country["region"])
        else:
            print("Could not get country information.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    # TODO 8: GET all countries in a region (try "Europe" or "Asia")
    # Endpoint: GET /region/<region_name>
    # Print: count, first 10 country names alphabetically
     # GET retrieves a collection of countries from one region
    url = BASE_URLS["restcountries"] + "/region/Asia"

    try:
        response = requests.get(
            url,
            params={"fields": "name"},
            timeout=10
        )

        print("\nGET", response.url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 200:
            countries = response.json()

            names = []

            for country in countries:
                names.append(country["name"]["common"])

            names.sort()

            print("Number of countries:", len(names))
            print("First 10 countries alphabetically:")

            for name in names[:10]:
                print("-", name)
        else:
            print("Could not get countries.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    # TODO 9: Handle an error
    # Try a country name that doesn't exist
    # Handle the response gracefully (don't crash)
    # A 404 status means the requested resource was not found
    url = BASE_URLS["restcountries"] + "/name/NotARealCountry123"

    try:
        response = requests.get(url, timeout=10)

        print("\nGET", url)
        print("Status:", response.status_code, response.reason)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code == 404:
            print("Country not found. The API returned a 404 error.")
        elif response.status_code == 200:
            print("Country found.")
        else:
            print("Unexpected status code:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)


# ============================================================
# Run all explorations
# ============================================================

if __name__ == "__main__":
    explore_jsonplaceholder()
    explore_pokeapi()
    explore_restcountries()
    print("\n=== Exploration complete! ===")