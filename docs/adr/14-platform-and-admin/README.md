# 14. Platform, CI and admin tools

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, Kafka UI replacement needed · **Tools:** Docker Compose, uv, GitHub Actions, Adminer, Kafka UI

## Context

The 25 services in `compose.yaml` must start the same way on another computer, in groups that fit in 8 GB. Every push must be checked.

## Comparison

| Running services | Strengths | Weaknesses for this lab |
|---|---|---|
| **Docker Compose** (chosen) | One file. Profiles start only the group you need. Secrets are mounted as files | One machine, no automatic failover |
| Kubernetes (kind, k3s) | Close to production | Takes memory the data services need, and adds many concepts |
| Podman Compose | No central daemon, can run without root | Compose features such as profiles and health conditions need testing |

| Python packages | Strengths | Weaknesses for this lab |
|---|---|---|
| **uv** (chosen) | Fast. Locks packages and installs the right Python version | Younger than pip and Poetry |
| Poetry | Mature, good for publishing libraries | Slower, does not cover Python versions as fully |
| pip with pip-tools | Closest to standard Python | More manual steps |

| CI | Strengths | Weaknesses for this lab |
|---|---|---|
| **GitHub Actions** (chosen) | Next to the code, free on standard runners for public repositories | Tied to GitHub |
| GitLab CI | Strong pipelines and self-hosting | The repository would have to move or be mirrored |
| Jenkins | Very flexible | A server to run and patch |

| Admin screens | Strengths | Weaknesses for this lab |
|---|---|---|
| **Adminer** (chosen) | One small container for PostgreSQL and MySQL | Basic interface |
| CloudBeaver | Richer editor, more databases | Heavier |
| **Kafka UI by Provectus** (chosen) | Shows topics, messages and connectors | No code changes since July 2024 |
| Kafbat UI | Active fork by the original core contributors | Needs a configuration check before switching |
| Redpanda Console | Good message viewer | Different configuration |

## Why these

- Compose profiles are what make this many tools possible on 8 GB.
- `uv.lock` makes the lab and CI use the same packages.
- The repository already lives on GitHub, so checks need no extra service. A self-hosted runner is avoided because the repository is public.

## Costs

- Metadata deployment runs from GitHub, so OpenMetadata needs a public HTTPS address ([setup](../../../openmetadata/README.md)).
- Kafka UI gets no security fixes. It is read-only here and bound to 127.0.0.1.

## Revisit when

Now for Kafka UI: test `ghcr.io/kafbat/kafka-ui`. Consider Kubernetes only if the lab moves to several machines.

Sources: [Compose profiles](https://docs.docker.com/compose/how-tos/profiles/), [uv](https://docs.astral.sh/uv/), [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [Provectus Kafka UI](https://github.com/provectus/kafka-ui), [Kafbat UI](https://github.com/kafbat/kafka-ui)
