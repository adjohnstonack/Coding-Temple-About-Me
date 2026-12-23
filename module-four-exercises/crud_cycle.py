import requests

# JSONPlaceholder API
base_url = "https://jsonplaceholder.typicode.com/todos"

# Step 1: CREATE
print("\nStep 1: CREATE")

new_todo = {
    "userId": 1,
    "title": "Complete Module 4",
    "completed": False
}

response = requests.post(base_url, json=new_todo)

print("Method: POST")
print("URL:", base_url)
print("Status Code:", response.status_code)

if response.status_code == 201:
    created_todo = response.json()
    todo_id = created_todo["id"]
    print("Result: Todo created with ID:", todo_id)
else:
    print("Result: Could not create todo.")
    raise SystemExit

# URL for the new todo
todo_url = f"{base_url}/{todo_id}"


# Step 2: READ
print("\nStep 2: READ")

response = requests.get(todo_url)

print("Method: GET")
print("URL:", todo_url)
print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Result: Todo found:", response.json())
else:
    print("Result: Todo not found.")


# Step 3: UPDATE
print("\nStep 3: UPDATE")

updated_todo = {
    "completed": True
}

response = requests.patch(todo_url, json=updated_todo)

print("Method: PATCH")
print("URL:", todo_url)
print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Result: Todo marked as completed.")
else:
    print("Result: Todo could not be updated.")


# Step 4: READ AGAIN
print("\nStep 4: READ AGAIN")

response = requests.get(todo_url)

print("Method: GET")
print("URL:", todo_url)
print("Status Code:", response.status_code)

if response.status_code == 200:
    todo = response.json()
    print("Result: Todo completed status:", todo["completed"])
else:
    print("Result: Could not verify the update.")


# Step 5: DELETE
print("\nStep 5: DELETE")

response = requests.delete(todo_url)

print("Method: DELETE")
print("URL:", todo_url)
print("Status Code:", response.status_code)

if response.status_code in [200, 204]:
    print("Result: Delete request successful.")
else:
    print("Result: Delete request failed.")


# Step 6: VERIFY
print("\nStep 6: VERIFY")

response = requests.get(todo_url)

print("Method: GET")
print("URL:", todo_url)
print("Status Code:", response.status_code)

if response.status_code == 404:
    print("Result: Todo not found.")
else:
    print("Result: Todo is still available.")

print("\nCRUD cycle complete!")
