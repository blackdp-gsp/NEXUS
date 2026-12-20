# PROJECT NEXUS

**A monochrome map dashboard for exploring public information.**

Created by **Pragadeesh** · Project contributors: **Sedric Jude** and **Alden Reinaldo**

PROJECT NEXUS is an educational application that brings selected aircraft, vessel, satellite, news, weather, camera and market information into one flat-map interface. It uses a Flask backend, a browser interface and an optional PySide6 desktop window. MySQL storage is optional.

![PROJECT NEXUS dashboard](assets/dashboard.png)

*Screenshot from a local test. The test computer's clock was different; displayed timestamps, counts and headlines are examples, not verified current data.*

## Quick start: Windows desktop

1. Download and extract the whole release ZIP. Install a compatible 64-bit version of Python, including the Python launcher (`py`) and the option to add Python to PATH.
2. Run **`INSTALL_WINDOWS.bat`**. Installation requires internet and may take time while PySide6 downloads.
3. Run **`START_NEXUS.bat`**. When asked for the MySQL password, enter **N** to skip the database, **Q** to quit, or enter the password for a configured database.
4. The application opens in a desktop window. Use the full-screen button or **F11**.

For details and troubleshooting, see [START_HERE.txt](START_HERE.txt) and [MYSQL_SETUP.txt](MYSQL_SETUP.txt). Windows installation and launch were not directly tested for this release.

## Run locally in a browser

Python and internet access are required. From the project folder, create and activate a virtual environment and install the web dependencies:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements-web.txt
```

Disable the optional database before launching:

```bash
# Windows PowerShell
$env:GODSEYE_NO_DB = "1"
python server.py
```

```bash
# macOS / Linux
GODSEYE_NO_DB=1 python server.py
```

Open **http://127.0.0.1:5000**. Keep the terminal running. Without MySQL, saved tracking history and activity logs are unavailable; browser-local settings can still be stored.

## Features

- Flat, zoomable map with monochrome styling, basemap choices and optional overlays.
- Available aircraft, vessel and calculated satellite positions, with search, details and clustering.
- News, weather, public cameras, exchange-rate charts and an AI assistant.
- Movable panels and optional local, sampled position history using MySQL.

Feeds can be delayed, partial, rate-limited or unavailable; map counts are not complete worldwide totals. Satellite positions are calculated and some vessel positions are last known fixes. **Do not use this project for navigation, emergencies, safety, security or financial decisions.** AI answers can be wrong; verify them against original sources.

See [Feature and data-source guide](docs/FEATURES.md) for controls, privacy and source details.

## Optional database

Create the `godseye_db` database and configure a suitable MySQL account before connecting. The app can create its tables; see [MYSQL_SETUP.txt](MYSQL_SETUP.txt). With tracking enabled, samples are collected while the app is open and position records older than 90 days are cleaned up. Object metadata and activity logs are not automatically deleted. Without a database, the rest of the dashboard can still be used.

## Privacy and security

- Online maps and data providers receive requests, IP addresses and, depending on the feature, selected coordinates or identifiers. AI questions and context go to third-party providers. Do not submit confidential information.
- The application has no login. Keep local tracking disabled for public deployments; localhost checks are not authentication and can be bypassed by proxy arrangements. See [PUBLISHING.md](PUBLISHING.md).
- Source URL strings in this release are **obfuscated, not encrypted secrets**. They and the creator notices can be recovered or changed by a recipient. Never put passwords, API keys or other secrets in client code or commits.
- Public hosting requires an independent security review, access controls, abuse protection and provider-terms review. GitHub Pages alone cannot run the Flask backend.

## Project structure

```text
index.html              Interface, styling and browser logic
main.py                 PySide6 desktop window and local server launcher
server.py               Flask routes, selected feeds and AI requests
database.py             Optional MySQL tables and sampled history
requirements.txt        Desktop dependencies
requirements-web.txt    Web-server dependencies
START_NEXUS.bat         Windows desktop launcher
INSTALL_WINDOWS.bat     Windows dependency installer
MYSQL_SETUP.txt         Optional database setup
PUBLISHING.md           Web publishing and safety notes
docs/FEATURES.md        Detailed controls and source notes
assets/dashboard.png    Local test screenshot
```

## Attribution and licensing

Creator credit: **Pragadeesh**; project contributor credits: **Sedric Jude** and **Alden Reinaldo**. This project is an independent educational adaptation inspired by World Monitor and public God's Eye projects; it is not their original software. Map data, APIs, libraries and icons belong to their respective providers and remain subject to their own licences and terms. The Lucide icon licence is included in [LUCIDE_LICENSE.txt](LUCIDE_LICENSE.txt).

No licence for the PROJECT NEXUS source is specified in this package. The copyright holders should choose an appropriate licence before granting reuse rights.
