# DNA double helix

Static site: `index.html` plus a local copy of three.js (`three.min.js`). No build step.

## Put it on Render
1. Create a GitHub repository and upload everything in this folder.
2. On render.com choose New > Static Site and connect that repository.
3. Leave the build command empty and set Publish Directory to `.`
   (or choose New > Blueprint and Render reads `render.yaml`).
4. When the deploy finishes, copy your URL (for example https://dna-double-helix.onrender.com).

## Make the QR code
    pip install "qrcode[pil]"
    python make_qr.py https://your-site-name.onrender.com
This saves `dna-qr.png`. Print it and test it with a phone before the fair.
