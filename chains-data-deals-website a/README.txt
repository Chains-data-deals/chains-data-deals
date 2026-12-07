CHAINS KAZA DATA SOLUTIONS - website (chainsdatadeals.com)

Open this folder in VS Code and open index.html (or use the Live Server extension).
Upload ALL files and the assets folder to your hosting (same folder, no changes needed).

CHANGING PRICES OR OFFERS
1. Edit src/offers.json (price "p", bundle "s", validity "v", night window "w").
2. Run:  python build.py   (needs Python 3, no extra packages)
3. Re-upload the generated .html files. Every page, the schema data and the sitemap update together.

CHANGING DESIGN: edit src/style.css and src/script.js, then run build.py again (it copies them to the root).

Do not put Daraja Consumer Secret, Passkey or production credentials in any frontend file.
