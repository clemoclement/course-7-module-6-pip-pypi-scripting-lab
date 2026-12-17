from datetime import datetime
import os

def generate_log(data):
    # TODO: Implement log generation logic

    # STEP 1: Validate input
    # Hint: Check if data is a list

    # STEP 2: Generate a filename with today's date (e.g., "log_20250408.txt")
    # Hint: Use datetime.now().strftime("%Y%m%d")

    # STEP 3: Write the log entries to a file using File I/O
    # Use a with open() block and write each line from the data list
    # Example: file.write(f"{entry}\n")

    # STEP 4: Print a confirmation message with the filename

    from datetime import datetime

import requests


def generate_log(data):
    # Step 1: validate input
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    # Step 2: filename with today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Step 3: write one entry per line
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Step 4: confirm
    print(f"Log written to {filename}")
    return filename


def fetch_data():
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1", timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print(f"Could not fetch data: {error}")
        return {}


if __name__ == "__main__":
    entries = ["User logged in", "User updated profile", "Report exported"]
    post = fetch_data()
    if post:
        entries.append(f"Fetched post: {post.get('title', 'No title')}")
    generate_log(entries)

    pass
