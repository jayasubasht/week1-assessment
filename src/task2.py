
import csv
import json
import os
import requests
from dotenv import load_dotenv

# 1. Load API key from .env
load_dotenv()
api_key = os.getenv("API_KEY")

if api_key:
    print("API key loaded successfully")
else:
    print("API key missing")


# 2. Read employee CSV file
employees = []

with open("data/employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        employees.append(row)

print("Rows read:", len(employees))


# 3. Write employees.json
with open("data/employees.json", "w") as file:
    json.dump(employees, file, indent=4)


# 4. Create high_earners.csv
high_earners = [
    emp for emp in employees
    if int(emp["salary"]) > 50000
]

with open("data/high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=employees[0].keys()
    )
    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# 5. Get users from REST API
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        headers={"X-Api-Key": api_key} if api_key else {},
        timeout=5
    )

    response.raise_for_status()
    users = response.json()

    print("\nFirst 3 users:")

    for user in users[:3]:
        print(
            user["id"], "-",
            user["name"], "-",
            user["email"]
        )

    # 6. Access nested JSON data
    for user in users[:3]:
        company = user.get("company", {}).get("name", "Unknown")
        print("Company:", company)

    # 7. Save API response to JSON
    with open("data/users.json", "w") as file:
        json.dump(users, file, indent=4)

    print("Users JSON saved successfully")

except requests.exceptions.Timeout:
    print("API request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)


# 8. Check 404 error
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("404 request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)
