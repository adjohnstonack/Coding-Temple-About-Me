import requests

url = "https://jsonplaceholder.typicode.com"

# Get all users
print("\nAll Users")

response = requests.get(url + "/users")
print("Status code:", response.status_code)

users = response.json()
print("Number of users:", len(users))

for user in users:
    print("Name:", user["name"])
    print("Email:", user["email"])
    print()


# Get posts from user 3
print("\nPosts from User 3")

response = requests.get(url + "/posts", params={"userId": 3})
print("Status code:", response.status_code)

posts = response.json()
print("Number of posts:", len(posts))

for post in posts:
    print("Title:", post["title"])


# Get comments from post 1
print("\nComments from Post 1")

response = requests.get(url + "/posts/1/comments")
print("Status code:", response.status_code)

comments = response.json()
print("Number of comments:", len(comments))

for comment in comments:
    print("Comment:", comment["body"])
    print()


# Create a new post
print("\nCreate New Post")

new_post = {
    "title": "Learning APIs",
    "body": "This is my first time using an API with Python.",
    "userId": 3
}

response = requests.post(url + "/posts", json=new_post)

print("Status code:", response.status_code)
print("Response:", response.json())