# Portfolio Website

A personal portfolio website with a built-in contact form powered by [Web3Forms](https://web3forms.com/).

## How to Run

1. Open `port.html` directly in a browser, or serve the folder locally:
   ```bash
   python -m http.server 8000
   ```
2. Open `http://localhost:8000/port.html`.

## Contact Form Setup (Optional)

To enable contact form submissions:
1. Get a free access key from [Web3Forms](https://web3forms.com/).
2. Open `port.html` and replace the placeholder in the hidden input:
   ```html
   <input type="hidden" name="access_key" value="YOUR_WEB3FORMS_ACCESS_KEY_HERE">
   ```
