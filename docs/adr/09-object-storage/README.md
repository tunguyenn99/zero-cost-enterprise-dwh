# 09. Object storage

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, replacement needed · **Tools:** MinIO (September 2025 release)

## Context

Iceberg files need S3-compatible storage that runs on one machine at no cost.

## Comparison

| Option | State on 31 December 2026 | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|---|
| **MinIO** (in use) | Repository archived, no longer maintained | Already configured and tested here | No fixes. Images are gone from Docker Hub | AGPL 3.0 |
| SeaweedFS | Active | Long history, S3 gateway, good with many small files | Several roles to understand (master, volume, filer) | Apache 2.0 |
| Garage | Active | Small and light, made for self-hosting | Supports a smaller part of the S3 API | AGPL 3.0 |
| RustFS | Active | Closest to MinIO in use | Young project | Apache 2.0 |
| Local folder | Always available | No service at all | Hides S3 access, which the lab wants to show | None |

## Why MinIO was chosen

- It was the usual S3 stand-in for local work, with one container and a web console.
- Its policies allow a Spark account limited to one path in one bucket ([setup.sh](../../../infra/minio/setup.sh)).

## Costs

- **A new machine cannot run `make cold` with the default settings.** On 31 December 2026, Docker Hub refused `minio/minio:RELEASE.2025-09-07T16-13-09Z` and `minio/mc:RELEASE.2025-08-13T08-35-41Z`. Machines that already hold both images still work.
- Do not delete those images before the replacement is done. To keep a copy: `docker save minio/minio:RELEASE.2025-09-07T16-13-09Z minio/mc:RELEASE.2025-08-13T08-35-41Z -o minio.tar`.
- Security problems found in MinIO will not be fixed upstream.

## Revisit when

Now. Test SeaweedFS first: it is active, has the longest record of the three replacements and uses a permissive licence. It passes if `archive_orders` succeeds, row counts match, and the Spark account is refused outside `archive/warehouse`. The bucket setup script and health check must change too, because both are specific to MinIO.

Sources: [MinIO repository notice](https://github.com/minio/minio), [SeaweedFS](https://github.com/seaweedfs/seaweedfs), [Garage](https://garagehq.deuxfleurs.fr/), [RustFS](https://github.com/rustfs/rustfs)
