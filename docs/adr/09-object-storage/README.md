# 09. Object storage

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, replacement needed · **Tools:** MinIO (September 2025 release)

![Chosen: MinIO. Compared with: SeaweedFS, Garage, RustFS](../images/09-tools.en.png)

## The basics

**Object storage** keeps files over the network by name instead of on a disk attached to your machine. It works like a cloakroom: you hand over an item, get a ticket, and show the ticket to get it back.

<img src="../images/photo-lockers.jpg" width="480" alt="Numbered lockers: you need the number, not the way inside. In object storage the number is called a key.">

*Numbered lockers: you need the number, not the way inside. In object storage the number is called a key. Photo: [allynfolksjr](https://www.flickr.com/photos/8070778@N02/45137714295), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

| | Ordinary disk | Object storage |
|---|---|---|
| Access | A path on the machine | A request over HTTP |
| Change part of a file | Yes | Usually the whole object is written again |
| Growth | Limited by the machine | Can spread over many machines |
| Good for | Operating systems, databases | Large data files, images, backups |

**S3** is Amazon's object storage service. Its way of making requests became so common that other software copies it, which is called being **S3-compatible**. That is why the lab can use MinIO on your machine in place of real S3. In the cloud, most of the code would stay the same and mainly the address and keys would change.

| Term | In plain words |
|---|---|
| Bucket | The largest container, here `archive` |
| Object | A file together with some description |
| Key | The object's full name. A `/` looks like a folder but is just part of the name |
| Access key / secret key | A user name and password for programs |
| Policy | Rules for which account may do what, and where |

**Try it:** on a machine that already has the MinIO images, run `make cold` and open http://localhost:19001 to see the `archive` bucket. After `archive_orders` has run, its Parquet files appear there.

### In the lab

![Iceberg metadata files in the MinIO web page. Every line is an object](../../screenshots/minio.png)

*Iceberg metadata files in the MinIO web page. Every line is an object.*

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
