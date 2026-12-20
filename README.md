# Cloud Security & DevSecOps Internship | Week 1

An educational security lab demonstrating repository hardening, secret scanning, vulnerability disclosure, and synthetic SIEM-style log generation.

## Overview

This project focuses on four areas of basic DevSecOps:

- **Repository Security:** Ignore rules for environment files, credentials, private keys, and unnecessary files.
- **Secret Detection:** Gitleaks configuration and automated GitHub Actions scanning.
- **Security Governance:** A vulnerability disclosure policy documented in `SECURITY.md`.
- **Synthetic Security Logs:** A Python-based generator that creates sample API activity, authentication failures, and IDOR probe events.

All generated telemetry is synthetic and intended for educational purposes.

## Repository Structure

```text
placement-ztcg-internship/
│
├── .github/
│   └── workflows/
│       └── security-scan.yml
│
├── logs/
│   └── synthetic_auth_logs.jsonl
│
├── scripts/
│   └── generate_logs.py
│
├── tests/
│   └── test_generator.py
│
├── .gitignore
├── .gitleaks.toml
├── README.md
└── SECURITY.md
```

## Requirements

- Python 3.11 or later
- Git
- GitHub account

No additional Python packages are required.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/omar-afnan/placement-ztcg-internship.git
```

Navigate into the project directory:

```bash
cd placement-ztcg-internship
```

## Generate Synthetic Security Logs

Run the generator:

```bash
python scripts/generate_logs.py
```

The generated logs are saved to:

```text
logs/synthetic_auth_logs.jsonl
```

### Supported Event Types

| Event | Description | HTTP Status |
|---|---|---:|
| `api_request` | Normal API activity | 200 |
| `authentication_failure` | Failed authentication event | 401 |
| `idor_probe` | Simulated unauthorized object access attempt | 403 |

Each event includes a timestamp, username, source IP, endpoint, status code, and severity.

The generator uses synthetic usernames and documentation-only IP address ranges.

## Run Unit Tests

Run the tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

The tests validate:

- Expected event generation count.
- Required fields in generated events.
- Valid event types.

## Secret Scanning

This project uses [Gitleaks](https://github.com/gitleaks/gitleaks) to detect accidentally exposed secrets.

Configuration is maintained in:

```text
.gitleaks.toml
```

The GitHub Actions workflow is located at:

```text
.github/workflows/security-scan.yml
```

The workflow runs automatically on:

- Pushes to the `main` branch.
- Pull requests targeting `main`.
- Manual workflow dispatch.

It performs secret scanning and executes the Python unit tests.

View the results in the repository's **Actions** tab.

## Security Policy

The repository includes `SECURITY.md`, which documents:

- Project security scope.
- Vulnerability reporting instructions.
- Response time targets.
- Responsible disclosure expectations.
- Testing and data-use boundaries.

Only synthetic data and authorized testing environments should be used.

## Security Best Practices

- Never commit real API keys, passwords, or private keys.
- Keep `.env` files and credentials out of version control.
- Use synthetic data for security demonstrations.
- Only test systems you own or have permission to assess.
- Review Gitleaks results before submitting changes.

## Project Status

**Week 1: Security Lab**

Educational implementation of basic repository security, secret scanning, security governance, and synthetic security telemetry.

This project is a learning exercise and is not intended to function as a production SIEM or security monitoring platform.

## Author

**Omar Afnan**

GitHub: [@omar-afnan](https://github.com/omar-afnan)
