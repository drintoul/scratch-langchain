# scratch-langchain

[![CI](https://github.com/drintoul/scratch-langchain/actions/workflows/ci.yaml/badge.svg)](https://github.com/drintoul/scratch-langchain/actions/workflows/ci.yaml)

Minimal LangChain "Hello World" app running in Docker, backed by an existing
Ollama service (Ollama is **not** started by compose — the app connects to one
you already run).

## Prerequisites

- Docker with the Compose plugin (`docker compose`)
- An Ollama server reachable from the Docker host (default: `localhost:11434`)
- The model pulled on that server, e.g. `ollama pull llama3.1:8b`

## Setup

Copy the example env file and edit it (`.env` is gitignored):

```sh
cp .env.example .env
```

| Variable       | Description                                              |
| -------------- | -------------------------------------------------------- |
| `OLLAMA_HOST`  | Base URL of the Ollama service                           |
| `OLLAMA_MODEL` | Model name to invoke, as shown by `ollama list`          |

The default `OLLAMA_HOST` uses `host.docker.internal` (mapped via
`extra_hosts` in `docker-compose.yaml`) so the container reaches Ollama on
`localhost:11434` of the host machine.

## Run

```sh
docker compose up --build
```

The `app` container sends one `invoke("Say hello world!")` to the model,
prints the response, and exits.

`app.py` is bind-mounted into the container, so later `docker compose up`
runs pick up local edits without `--build`. A rebuild is only needed when
`requirements.txt` or `Dockerfile` changes.

To run without compose, pass the env file and the host mapping manually:

```sh
docker run --env-file .env --add-host=host.docker.internal:host-gateway scratch-langchain-app:latest
```

(The plain `docker run` has no bind mount — add `-v ./app.py:/app/app.py`
if you want the same live-edit behavior.)

## Files

| File                  | Purpose                                            |
| --------------------- | -------------------------------------------------- |
| `app.py`              | LangChain hello-world (`ChatOllama.invoke`)        |
| `Dockerfile`          | `python:3.13-slim` image that runs `app.py`        |
| `requirements.txt`    | Python deps (`langchain-ollama`)                   |
| `docker-compose.yaml` | Single `app` service; bind-mounts `app.py`         |
| `.env`                | Secrets/config (gitignored)                        |
| `.env.example`        | Committed template for `.env`                      |
| `.dockerignore`       | Keeps `.env` and other files out of the image      |
| `.github/`            | Commented CI/release workflows + Dependabot config |

## CI/CD

- **CI** (`ci.yaml`) runs on pushes and PRs to `main`: `lint` (ruff),
  `security` (gitleaks + pip-audit), and `e2e` (Docker build + run against a
  live Ollama container). `main` is protected — these checks must pass.
- **Release** (`release.yaml`) publishes the image to GHCR on `v*` tags.
- **Dependabot** updates actions, pip deps, and the Docker base image weekly.

## Security

See [SECURITY.md](SECURITY.md) for the vulnerability reporting policy.

## License

[MIT](LICENSE) — © 2026 David R. Rintoul
