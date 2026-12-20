# PROJECT NEXUS — release notes

## Included

- Light monochrome dashboard and flat map.
- Aircraft, vessel and satellite views, public data feeds, news, weather, cameras, markets and an AI assistant.
- Optional MySQL-compatible sampled history and a PySide6 desktop launcher.
- Creator notices in the source and URL-string obfuscation.
- Windows setup scripts, web dependencies and publishing guidance.

## Important notes

- Online data may be delayed, partial or unavailable. This project is not for safety-critical or financial decisions.
- The URLs are obfuscated, not secret or protected by encryption. Notices can be removed by anyone who can edit the files.
- The database is optional. When skipped, tracking history and activity logs are not saved.
- The local database workflow was exercised using MariaDB, not Oracle MySQL Server. The Windows installer and batch launchers were not directly tested for this release.
- A browser regression check covered desktop/mobile navigation, settings, AI-dialog behaviour, map selection and cloud-layer error handling. Some data paths used controlled responses.
