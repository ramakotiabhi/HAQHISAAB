# Changelog

## Round 2 submission candidate
- Documented current capabilities and known limitations.
- Updated Docker Compose so the container can start without an API key.
- Added a container health check.
- Documented one-command startup, persistent SQLite volume, API routes and acceptance tests.
- Explicitly documented that beneficiary authentication/access isolation, evidence uploads and government integrations are not implemented.


## Voice-greeting welcome experience
- Added a branded Namaste welcome screen before the main application.
- Added Telugu, Hindi and English language selection on the welcome screen.
- Added spoken entry phrases: Telugu “నమస్కారం” (also accepts common Latin-script Namaskaram variants), Hindi “नमस्ते” / “नमस्कार”, and English “Hi” / “Hello”.
- Reuses the existing Sarvam Saaras v4 live transcription WebSocket; the app opens only after a matching final transcript is received.
- Displays the recognized greeting and gives microphone/service error feedback.
- Clarifies that the greeting is an entry interaction, not identity verification.
- Updated Docker startup to respect the hosting platform PORT environment variable.
