"""Make a QR code PNG for your live Render URL.

Setup:  pip install "qrcode[pil]"
Run:    python make_qr.py https://your-site-name.onrender.com
"""
import sys
import qrcode

if len(sys.argv) != 2 or not sys.argv[1].startswith("http"):
    sys.exit("Usage: python make_qr.py https://your-site-name.onrender.com")

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=20, border=4)
qr.add_data(sys.argv[1])
qr.make(fit=True)
qr.make_image(fill_color="#0a1625", back_color="white").save("dna-qr.png")
print("Saved dna-qr.png for", sys.argv[1])
