# Flink CDC

[Tiếng Việt](#luồng-flink-cdc)

CDC path A: PostgreSQL to Doris without Kafka.

| File | Purpose |
|---|---|
| `orders.sql` | Source table, Doris sink and the streaming INSERT |
| `start.sh` | Fills in passwords from `/run/secrets` in a temporary file, then runs the SQL client |
| `Dockerfile` | Flink 1.20 with two connectors, verified by SHA-256 |

Run `make flink`, test with `make cdc-test`, stop with `make stop-cdc`. Do not run it alongside the Kafka path. Checkpoints are not kept across restarts. SQL client output is hidden because it echoes the passwords.

# Luồng Flink CDC

Luồng CDC A: từ PostgreSQL vào Doris, không qua Kafka.

| File | Chức năng |
|---|---|
| `orders.sql` | Bảng nguồn, sink Doris và câu INSERT chạy liên tục |
| `start.sh` | Điền mật khẩu từ `/run/secrets` vào file tạm rồi chạy SQL client |
| `Dockerfile` | Flink 1.20 với hai connector, kiểm tra bằng SHA-256 |

Chạy `make flink`, kiểm thử bằng `make cdc-test`, dừng bằng `make stop-cdc`. Không chạy cùng lúc với luồng Kafka. Checkpoint không được giữ lại khi khởi động lại. Đầu ra của SQL client bị ẩn vì nó in lại mật khẩu.
