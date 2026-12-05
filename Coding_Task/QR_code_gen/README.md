QR Code Generator
Description
This project is a simple Python program that generates QR codes for websites. The user can enter a website URL, and the program creates a scannable QR code and saves it as a PNG image.

Features
- Generate QR codes for website URLs.
- Automatically adds `https://` if the user does not enter a protocol.
- Checks if the URL input is empty.
- Saves the generated QR code as a PNG image.
- Uses black QR code squares with a white background.

Requirements
- Python 3
- qrcode
- Pillow

Installation
Install the required libraries using pip:

bash
pip install qrcode[pil]

## How to Run
1. Make sure both `main.py` and `QRGEN.py` are in the same folder.
2. Run the main program:
python main.py

3. Enter `Y` to generate a QR code.
4. Enter the website URL.
5. The QR code will be saved as `website_qr.png` in the project folder.


## Example
Input:
Would you like to make a QR code to a site? Y/N: Y
Enter the website URL: (example) google.com


Output:
Saved scannable PNG image to website_qr.png

# IMPROVEMENT: (made by Khiem Nguyen)
Compared to the original version (https://github.com/hoomanehedayati/qrcode_gen)

## URL Checking (QRGEN.py)
- New normalize_url() function that checks the URLs before the QR code is made.
- Rejects URLs that contain spaces.
- Rejects links that are not real website, such as mailto:, tel:, javascript:..., while still allowing port numbers (ex: localhost:8000)
- Rejects inputs that are not website addresses, such as "hello" (While real domain needs a dot; localhost is an exception)
- All checks are inside QRGEN.py, so any other programs can use without a problem.

## Saving images
- Images are no longer overwritten. If website_qr.png exists, the new image is saved as website_qr_1.png,...
- Images always saved in the project folder, no matter which folder the program is started from.'
- Full path of the saved image is shown.

## ui.py
- The program ask again after a wrong Y/N answer or an invalid URL, no more quitting the program.
- Shows the install command if the QR code library is missing, instead of crashing.
