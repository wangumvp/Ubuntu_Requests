# Image Downloader - Fixed Version
import requests
import os
from urllib.parse import urlparse

def main():
    print("🌐 Welcome to the Friendly Image Downloader!")
    print("=" * 50)
    
    # Get the URL from user
    url = input("📸 Please enter the URL of the image you want to download: ").strip()
    
    # Check if user entered anything
    if not url:
        print("❌ Oops! You didn't enter anything. Please try again.")
        return
    
    print(f"🔗 You entered: {url}")
    print("⏳ Starting download...")
    
    try:
        # Create directory
        directory = "Fetched_Images"
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Using folder: {directory}")
        
        # Download the image
        response = requests.get(url, timeout=30)
        response.raise_for_status()  # Check for HTTP errors
        
        # Get filename from URL or create one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no proper filename, create one
        if not filename or '.' not in filename:
            # Guess file extension from content type
            content_type = response.headers.get('content-type', '')
            if 'jpeg' in content_type or 'jpg' in content_type:
                extension = 'jpg'
            elif 'png' in content_type:
                extension = 'png'
            elif 'gif' in content_type:
                extension = 'gif'
            elif 'webp' in content_type:
                extension = 'webp'
            else:
                extension = 'jpg'  # default
            
            filename = f"downloaded_image.{extension}"
            print(f"📝 Generated filename: {filename}")
        else:
            print(f"📝 Using filename from URL: {filename}")
        
        # Save the image
        file_path = os.path.join(directory, filename)
        
        # Check if file already exists
        if os.path.exists(file_path):
            print(f"⚠️  File already exists! Will overwrite: {filename}")
        
        with open(file_path, 'wb') as file:
            file.write(response.content)
        
        print(f"✅ SUCCESS! Image downloaded and saved!")
        print(f"📍 Location: {file_path}")
        print(f"📊 Size: {len(response.content):,} bytes")
        
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: The website returned an error - {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Could not connect to the website.")
        print("   Please check:")
        print("   - Your internet connection")
        print("   - If the URL is correct")
        print("   - If the website is accessible")
    except requests.exceptions.Timeout:
        print("❌ Timeout Error: The download took too long.")
        print("   Please try again or check your internet connection.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Download Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# This makes sure the code runs when we execute the file
if __name__ == "__main__":
    main()
    print("\n" + "=" * 50)
    input("Press Enter to exit...")