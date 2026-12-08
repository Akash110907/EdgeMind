# Security Policy

## Reporting

Please do not publish credentials, private data or exploitable details in public issues. Contact the repository owner privately through GitHub to report a security concern.

## Secrets and network use

- Keep Wi-Fi credentials in a local `firmware/EdgeMind_ESP32S3/secrets.h` file; commit only `secrets.h.example`.
- Rotate any credential that may have been exposed. `.gitignore` does not remove secrets already committed to history.
- The prototype Flask receiver uses plain HTTP and is intended only for a trusted local network. Do not expose it to the public internet.
- Do not upload private or identifiable audio recordings without appropriate consent and permission.
