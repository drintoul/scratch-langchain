# Contributing

Thanks for your interest in contributing. This project is intentionally
minimal — please keep it that way.

## Reporting issues

- Search existing issues before opening a new one.
- Include reproduction steps, expected vs. actual behavior, and the output of
  `docker compose config` where relevant.
- For security issues, do **not** open a public issue — see
  [SECURITY.md](SECURITY.md).

## Development

Prerequisites: Docker with the Compose plugin, and an Ollama server with the
model from `.env` already pulled.

```sh
docker compose up --build
```

The container runs `app.py` once and exits.

## Submitting changes

1. Fork the repo and create a branch from `main`.
2. Keep changes small and focused — one concern per PR.
3. Follow the existing style: minimal code, no unnecessary dependencies or
   configuration. If a change requires a new dependency, justify it.
4. Verify with `docker compose up --build` — the container must print a
   response and exit with code 0.
5. Never commit `.env` or other secrets. It is gitignored — keep it that way.
6. Update `README.md` if your change affects setup or usage.

## Commit style

Concise imperative messages explaining the *why* (e.g.
`Use slim base image to reduce pull time`), not a restatement of the diff.
