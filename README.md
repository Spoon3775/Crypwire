<p align="center">
  <img src="assets/crypwire.svg" alt="Crypwire logo" width="110" />
</p>

<h1 align="center">Crypwire</h1>

**Crypwire** is a cross-platform, open-source Python CLI tool for creating and verifying **cryptographically signed directory manifests**.

The name is a play on Python's [`cryptography`](https://cryptography.io/) library and Tripwire. Unlike traditional server-only integrity checkers, Crypwire is designed to run cleanly across **Windows, Linux, and macOS** — whether you're protecting personal files, verifying backups and archives, checking software releases, or monitoring servers.

> **Status:** Early development (Phase 1 MVP). Interfaces and manifest format are still settling.

## How It Works

1. **`keygen`** — Generates a passphrase-protected **Ed25519** key pair (private key encrypted at rest by default) with a public key fingerprint (`key_id`).
2. **`init`** — Recursively scans a target directory (without following symlinks), hashes regular files in binary mode in fixed-size chunks with **SHA-256**, sorts entries by relative POSIX path, and writes a **single signed envelope** containing the manifest payload and its Ed25519 signature.
3. **`verify`** — Fails closed: parses the outer envelope strictly, verifies the signature over the exact raw payload bytes *before* decoding the manifest, validates schema and path safety, and compares the manifest against the live directory to flag:
   - **Modified** files (size or digest mismatch)
   - **Missing** files
   - **Added** (untracked) files
   - **Type changes** (e.g., a tracked regular file replaced with a symlink)
   - **Unreadable / special** files

## Design Principles

- **Cross-platform by design:** Stores relative POSIX paths and separates **portable integrity data** (path, type, size, hash) from optional OS-specific metadata.
- **Defensive filesystem handling:** Never follows symlinks during scanning or hashing. In Phase 1, symlinks and special files are skipped with a warning on `init`, and any tracked regular file replaced by a symlink fails verification.
- **Single signed envelope:** Wraps the exact serialized payload bytes and signature metadata into one atomic file, avoiding fragile JSON re-serialization/canonicalization issues and leaving clean room for future multi-signer quorums or optional payload encryption.
- **Passphrase-protected keys by default:** Private keys are encrypted when saved and never overwritten silently.
- **Minimal dependencies:** Built with Python **3.11+**, stdlib `argparse`, and `cryptography`.

## Planned Architecture

```text
Crypwire/
├── pyproject.toml
├── src/
│   └── crypwire/
│       ├── cli.py          # Thin argparse wrapper (commands, prompts, exit codes)
│       ├── crypto/
│       │   ├── keys.py     # Key generation, fingerprints, encrypted PEM I/O
│       │   ├── hasher.py   # Chunked binary file hashing
│       │   └── signer.py   # Signing and verification over raw bytes
│       ├── scanner.py      # Safe directory traversal and entry classification
│       ├── manifest.py     # Versioned envelope/payload schema, validation, diffing
│       ├── trust.py        # Trusted public key loading (keyring/rotation seam)
│       └── reporters.py    # Output formatting (human-readable now, extensible later)
└── tests/                  # Unit tests and adversarial tamper tests
```

## Roadmap

### Phase 1 — MVP (Current)
- [ ] Package skeleton (`pyproject.toml` + `src/crypwire/` + `tests/`)
- [ ] `keygen`, `init`, and `verify` using Ed25519 + SHA-256
- [ ] Versioned single signed envelope schema
- [ ] Adversarial tamper & edge-case test suite

### Future Phases
- Pluggable hash and signature algorithms
- Trusted keyrings, key pinning, and key rotation
- Multi-signer quorum verification
- Optional manifest encryption
- Configurable symlink handling (e.g., recording link targets without following)
- Pluggable reporters (JSON, CI formats, alerts/webhooks)

## Requirements

- Python **3.11+**
- [`cryptography`](https://cryptography.io/)

## License

Licensed under the [Apache License, Version 2.0](LICENSE).
