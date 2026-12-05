import os
import re
from urllib.parse import urlparse

import qrcode

# Folder that contains this file, so images are saved here no matter
# where the program is started from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) # Full path of this file -> its folder


def normalize_url(url: str) -> str:
    url = url.strip()
    if not url: # Check if user did or didn't input the URL
        raise ValueError("URL cannot be empty.")
    if " " in url: # Check if there are any white spaces left in the URL
        raise ValueError("URL cannot contain spaces.")

    ''' Check without :// '''
    # Other schemes written without "//" (e.g. mailto:, tel:) are not websites.
    # "name:123" is allowed because that is a host with a port number.
    if "://" not in url and re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:(?!\d)", url): # Check if the url is a real website or not
        raise ValueError("Only http:// and https:// websites are supported.")

    # Case-insensitive check, so HTTP://... or HTTPS://... is not prefixed again
    if "://" not in url: # Check if scheme type is in the url?
        url = f"https://{url}" # If not, assign the scheme type to url

    ''' Check with :// '''
    parsed = urlparse(url)
    if parsed.scheme.lower() not in ("http", "https"):
        raise ValueError("Only http:// and https:// websites are supported.")

    host = parsed.hostname or ""
    if "." not in host and host != "localhost":
        raise ValueError("That does not look like a website address (e.g. google.com).")

    return url


def unique_path(filename: str) -> str:
    """Returns a path inside BASE_DIR that does not overwrite an existing file."""
    name, exist = os.path.splitext(filename)
    path = os.path.join(BASE_DIR, filename)
    count = 1
    while os.path.exists(path):
        path = os.path.join(BASE_DIR, f"{name}_{count}{exist}")
        count += 1
    return path


def generate_qr_code(
    url: str,
    filename: str = "website_qr.png",
    fill_color: str = "black",
    back_color: str = "white",
) -> str:
    """Creates a QR code PNG for the URL and returns the saved file path."""
    url = normalize_url(url)

    # Configure the QR code layout and error correction
    qr = qrcode.QRCode(
        version=1,  # Controls size (1 is 21x21, scales automatically with fit=True)
        error_correction=qrcode.constants.ERROR_CORRECT_L,  # ~7% error recovery
        box_size=10,  # Pixel size of each individual square
        border=4,  # Thickness of the white border (minimum standard is 4)
    )

    qr.add_data(url)
    qr.make(fit=True)

    # Render and save the image without overwriting older ones
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    path = unique_path(filename)
    img.save(path)
    return path


if __name__ == "__main__":
    user_url = input("Enter the website URL: ").strip()
    try:
        output_file = generate_qr_code(user_url)
        print(f"QR code generated and saved as '{output_file}'")
    except ValueError as error:
        print("Error:", error)
    except OSError as error:
        print("Error: could not save the image:", error)
