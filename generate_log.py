from datetime import datetime
import argparse
import requests


def generate_log(entries, output_dir="."):
    """Write a list of log entries to log_YYYYMMDD.txt and return the file path."""
    if not isinstance(entries, list):
        raise ValueError("entries must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    filepath = (
        f"{output_dir.rstrip('/')}/{filename}" if output_dir != "." else filename
    )

    with open(filepath, "w", encoding="utf-8") as file:
        for entry in entries:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filepath


def fetch_sample_post():
    """Fetch a sample post from JSONPlaceholder using requests."""
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1", timeout=10
    )
    if response.status_code == 200:
        return response.json()
    return {}


def main():
    parser = argparse.ArgumentParser(
        description="Generate a dated log file and fetch sample API data."
    )
    parser.add_argument(
        "messages",
        nargs="*",
        help="Optional log entries to write (defaults to sample entries).",
    )
    parser.add_argument(
        "--fetch-post",
        action="store_true",
        help="Fetch and print a sample post title via requests.",
    )
    args = parser.parse_args()

    log_data = (
        args.messages
        if args.messages
        else ["User logged in", "User updated profile", "Report exported"]
    )
    generate_log(log_data)

    if args.fetch_post:
        post = fetch_sample_post()
        print("Fetched Post Title:", post.get("title", "No title found"))


if __name__ == "__main__":
    main()
