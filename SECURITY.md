# Security Policy

## Supported Versions

Only the latest commit on `main` is supported. There are no released
versions.

| Version        | Supported |
| -------------- | --------- |
| `main` (HEAD)  | Yes       |
| anything older | No        |

## Reporting a Vulnerability

**Do not open a public issue for security vulnerabilities.**

Report privately via
[GitHub Security Advisories](https://github.com/drintoul/scratch-langchain/security/advisories/new)
(preferred), or by emailing the maintainer (see the git commit history for
the contact address).

Please include:

- A description of the vulnerability and its impact
- Steps to reproduce or a proof of concept
- Any suggested mitigation, if known

You can expect an acknowledgment within a few days. If the report is
accepted, a fix will land on `main` and the advisory will be published with
credit to the reporter (unless anonymity is requested).

## Notes

- `.env` contains secrets/config and is gitignored. Never commit it or paste
  its contents into issues or PRs.
- This app connects to an Ollama server over plain HTTP. Run it only against
  an Ollama instance on a trusted host or network, and do not expose Ollama
  to untrusted networks.
- Dependency updates come through `requirements.txt` — pin or audit
  dependencies as needed for your environment.
