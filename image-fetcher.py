import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    # Prompt user for image URL
    url = input("Enter the image URL: ").strip()
    
    try:
        # Send GET request
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise error for bad status codes

        # Create directory if not exists
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # if URL has no filename
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"

        save_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image saved successfully at: {save_path}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Connection failed. Please check your internet.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
