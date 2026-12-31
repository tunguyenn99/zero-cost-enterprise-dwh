# OpenMetadata

[English](README.md) · **Tiếng Việt**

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

Kết quả test của dbt chưa được đưa lên. Khi đổi phiên bản thư viện, sửa `requirements.in` rồi chạy `uv pip compile --python-version 3.11 --generate-hashes openmetadata/requirements.in -o openmetadata/requirements.txt`. Giữ phiên bản trùng với image máy chủ.
