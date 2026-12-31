# Luồng Flink CDC

[English](README.md) · **Tiếng Việt**

Luồng CDC A: từ PostgreSQL vào Doris, không qua Kafka.

| File | Chức năng |
|---|---|
| `orders.sql` | Bảng nguồn, sink Doris và câu INSERT chạy liên tục |
| `start.sh` | Điền mật khẩu từ `/run/secrets` vào file tạm rồi chạy SQL client |
| `Dockerfile` | Flink 1.20 với hai connector, kiểm tra bằng SHA-256 |

Chạy `make flink`, kiểm thử bằng `make cdc-test`, dừng bằng `make stop-cdc`. Không chạy cùng lúc với luồng Kafka. Checkpoint không được giữ lại khi khởi động lại. Đầu ra của SQL client bị ẩn vì nó in lại mật khẩu.
