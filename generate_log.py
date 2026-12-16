from datetime import datetime
import requests


def generate_log(log_data):
    """Writes a list of log entries to a timestamped text file."""
    if not isinstance(log_data, list):
        raise ValueError("Input must be a list of log entries.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetches sample post data from a public API."""
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=5)
        if response.status_code == 200:
            return response.json()
    except requests.RequestException:
        pass
    return {}


if __name__ == "__main__":
    post = fetch_data()
    post_title = post.get("title", "No title found")
    print(f"Fetched Post Title: {post_title}")

    sample_logs = [
        "User logged in",
        "User updated profile",
        "Report exported",
        f"Fetched API post: {post_title}",
    ]
    generate_log(sample_logs)
