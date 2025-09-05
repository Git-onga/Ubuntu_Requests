import requests
import os
import hashlib
from urllib.parse import urlparse


def get_filename_from_url(url):
    """Extract filename from URL, or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If the URL ends with '/' and has no file
        filename = "downloaded(8).jpg"
    return filename


def get_file_hash(content):
    """Generate a hash of the file content to detect duplicates."""
    return hashlib.md5(content).hexdigest()


def fetch_image(url):
    # Create directory if not exists
    os.makedirs("Fetched_Images", exist_ok=True)

    # If input looks like a local file path
    if os.path.isfile(url):
        filename = os.path.basename(url)
        filepath = os.path.join("Fetched_Images", filename)
        with open(url, 'rb') as src, open(filepath, 'wb') as dst:
            dst.write(src.read())
        print(f"✓ Copied local image: {filename}")
        return

    # Otherwise, assume it's a web URL
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
    filepath = os.path.join("Fetched_Images", filename)

    with open(filepath, 'wb') as f:
        f.write(response.content)

    print(f"✓ Successfully fetched: {filename}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in urls:
        url = url.strip().strip('"')  # remove spaces and quotes
        try:
            fetch_image(url)
        except Exception as e:
            print(f"✗ Connection error while fetching {url}: {e}")

    print("\nConnection strengthened. Community enriched.")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs separated by commas
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    # Clean whitespace
    urls = [url.strip() for url in urls if url.strip()]

    # Create directory
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Track duplicates
    seen_hashes = set()

    # Process each URL
    for url in urls:
        fetch_image(url, save_dir, seen_hashes)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
