# Publishing PROJECT NEXUS

PROJECT NEXUS includes a Python Flask backend. It cannot run as a fully functional site on static-only hosting (including Cloudflare Pages alone). Deploy the entire folder to a Python-capable web host, then optionally connect your domain or Cloudflare proxy to that host.

## Web host configuration

- Python: 3.10–3.13 (Linux recommended for the web host).
- Build/install command: `pip install -r requirements-web.txt`
- Start command: `gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 8 --timeout 120 server:app`
- Environment variable: `GODSEYE_NO_DB=1` to run without MySQL. Activity is not saved to MySQL in this mode.
- The host must provide `PORT`, HTTPS, outbound internet access, and enough resources for upstream feeds. For a local web-hosting test, use `gunicorn --bind 127.0.0.1:5000 --workers 1 --threads 8 --timeout 120 server:app`.

The Procfile contains a compatible start command for hosts that recognize Procfiles. Keep `index.html`, `server.py`, and `database.py` together. `requirements.txt` and `main.py` are for the optional PySide6 desktop version; the web deployment uses `requirements-web.txt` and does not need PySide6.

## Cloudflare

Cloudflare can provide DNS and an HTTPS proxy in front of your running Python host. Configure the hostname in your host and follow Cloudflare's DNS and SSL instructions. A temporary Cloudflare Quick Tunnel URL is for testing, not a permanent publication address. This package does not create a public URL or domain automatically.

## Before making it public

- Review each data, imagery, camera, video and AI provider's current terms, attribution, usage limits and suitability for public/commercial hosting. Feeds may fail, be delayed, change, or restrict embedding.
- The app has no login and its endpoints can be called by visitors. Add appropriate hosting-layer access controls, rate limits, abuse protection, monitoring, and a privacy policy before wider release. Do not expose secrets in code or client files.
- Searches, AI prompts and other requests may be sent to third parties. USGS, NASA, NOAA and Open-Meteo receive direct browser requests and visitor IP addresses; Open-Meteo receives selected coordinates. Fintraffic, Open Waters, ADSBDB, Frankfurter and open.er-api.com also receive direct browser requests and visitor IP addresses; Open Waters receives map-area or ship IDs and ADSBDB receives aircraft identifiers. If enabling optional MySQL logging, initialize the database and review its credentials, access controls, retention and privacy obligations first; without MySQL activity is not saved on the server.
- Map imagery is not live; aircraft, vessels and satellites are incomplete or estimates. Never rely on this dashboard for safety or navigation.
- Test the published host in your target browsers and on mobile. A shared/free host may sleep or throttle requests, and external sources can be unavailable. The desktop wrapper was not tested in this environment.

For desktop setup, controls, sources and limitations, see README.md.
