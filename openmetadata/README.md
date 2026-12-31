# OpenMetadata

[Tiếng Việt](#openmetadata-tiếng-việt)

A searchable catalog of the warehouse: what each table means, its columns, and where its data comes from.

| Source | What it adds | Deployed by |
|---|---|---|
| `doris.yaml` | Tables, views and columns in Bronze, Silver and Gold | `make metadata`, on the lab machine |
| `dbt.yaml` | Descriptions and lineage from the dbt project | `make metadata`, and CI on every push to `main` |

| File | Purpose |
|---|---|
| `Dockerfile`, `requirements.txt` | One image for both the lab and CI, with packages locked by hash |
| `run.sh` | Entry point. Reads the token from stdin |
| `preflight.py` | Fails the deploy when the server is unreachable, the token is rejected or the service is missing |
| `deploy.sh` | Deploys to the lab's own server |
| `bot_token.py` | Replaces the default admin password on first use, then prints the ingestion bot token |

## Run it on the lab

OpenMetadata uses about 2.5 GB of memory. On an 8 GB machine, run `make stop-cdc` first and stop Airflow, Superset and monitoring.

```sh
make openmetadata   # start the server
make metadata       # deploy structure, descriptions and lineage
```

Open http://localhost:18585 and sign in as `admin@open-metadata.org` with the password in `.local/secrets/omd_admin`. Run `make metadata` once before using CI, because dbt metadata attaches to tables that must already exist.

## Deploy from CI

The `deploy-metadata` job in `.github/workflows/ci.yml` runs after the checks pass on `main`. It is skipped until you set it up:

1. Give OpenMetadata an HTTPS address that GitHub can reach. A lab on `127.0.0.1` cannot be reached.
2. In the repository settings, add the **repository variable** `OMD_HOST`, for example `https://metadata.example.org/api`.
3. Create the environment `openmetadata`, limit it to the `main` branch, and add the secret `OMD_TOKEN` with the ingestion bot token.

To print the token of the lab server: `OMD_HOST=http://127.0.0.1:18585/api .venv/bin/python openmetadata/bot_token.py`. Treat it like a password.

This repository is public, so do not attach a self-hosted runner to reach a private server. A pull request from a fork could run code on that machine.

## Limits

dbt test results are not published. To change package versions, edit `requirements.in` and run `uv pip compile --python-version 3.11 --generate-hashes openmetadata/requirements.in -o openmetadata/requirements.txt`. Keep the version equal to the server image.

# OpenMetadata (tiếng Việt)

Danh mục tra cứu của kho dữ liệu: mỗi bảng có ý nghĩa gì, gồm cột nào, dữ liệu đến từ đâu.

| Nguồn | Bổ sung | Deploy bằng |
|---|---|---|
| `doris.yaml` | Bảng, view và cột của Bronze, Silver, Gold | `make metadata`, trên máy lab |
| `dbt.yaml` | Mô tả và lineage từ dự án dbt | `make metadata`, và CI mỗi lần push vào `main` |

| File | Chức năng |
|---|---|
| `Dockerfile`, `requirements.txt` | Một image dùng chung cho lab và CI, thư viện khóa bằng hash |
| `run.sh` | Điểm khởi chạy. Đọc token từ stdin |
| `preflight.py` | Báo lỗi khi không gọi được máy chủ, token bị từ chối hoặc chưa có service |
| `deploy.sh` | Deploy vào máy chủ của lab |
| `bot_token.py` | Lần đầu thì thay mật khẩu admin mặc định, sau đó in token của ingestion bot |

## Chạy trên lab

OpenMetadata dùng khoảng 2,5 GB bộ nhớ. Với máy 8 GB, chạy `make stop-cdc` trước và dừng Airflow, Superset, phần giám sát.

```sh
make openmetadata   # bật máy chủ
make metadata       # deploy cấu trúc, mô tả và lineage
```

Mở http://localhost:18585, đăng nhập `admin@open-metadata.org` với mật khẩu trong `.local/secrets/omd_admin`. Hãy chạy `make metadata` một lần trước khi dùng CI, vì metadata của dbt chỉ gắn được vào bảng đã có.

## Deploy từ CI

Job `deploy-metadata` trong `.github/workflows/ci.yml` chạy sau khi các bước kiểm tra đạt trên `main`. Job được bỏ qua cho tới khi bạn cấu hình:

1. Cho OpenMetadata một địa chỉ HTTPS mà GitHub gọi tới được. Lab ở `127.0.0.1` thì không gọi được.
2. Trong phần cài đặt của repo, thêm **repository variable** `OMD_HOST`, ví dụ `https://metadata.example.org/api`.
3. Tạo environment `openmetadata`, giới hạn cho nhánh `main`, và thêm secret `OMD_TOKEN` là token của ingestion bot.

In token của máy chủ lab: `OMD_HOST=http://127.0.0.1:18585/api .venv/bin/python openmetadata/bot_token.py`. Hãy giữ token như mật khẩu.

Repo này public, vì vậy không gắn self-hosted runner để gọi vào máy chủ nội bộ. Pull request từ một bản fork có thể chạy mã trên máy đó.

## Giới hạn

Kết quả test của dbt chưa được đưa lên. Khi đổi phiên bản thư viện, sửa `requirements.in` rồi chạy lệnh `uv pip compile` ở phần tiếng Anh. Giữ phiên bản trùng với image máy chủ.
