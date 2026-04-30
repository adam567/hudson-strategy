# hudson-strategy

A single password-protected page summarizing a working recommendation for a senior-parent lead pipeline.

## Build

```
python encrypt.py
```

This reads `content.html`, AES-256-GCM encrypts it with PBKDF2(SHA-256, 250k iterations) using the passphrase, and writes the encrypted blob into `index.html` from `index.template.html`.

To change the content, edit `content.html` and re-run. To change the passphrase, edit `encrypt.py`.

## Notes

- Decryption is purely client-side (Web Crypto API). No server, no analytics, no third party other than the feedback form.
- `robots.txt` and `<meta robots>` both set to noindex/disallow.
- Feedback form posts to FormSubmit.co, which forwards to the configured email after a one-time confirmation click.
