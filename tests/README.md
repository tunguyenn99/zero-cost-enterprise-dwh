# Tests

[Tiếng Việt](#kiểm-thử)

| Path | Checks | Run with |
|---|---|---|
| `unit/test_pipeline.py` | CDC event handling, snapshot validation, simulated history | `make test` |
| `unit/test_security.py` | Generated credentials, Compose port and privilege rules, `.env.example` | `make test` |
| `integration/test_permissions.py` | Each database account can do its job and nothing more | `make permissions` |
| `integration/cdc_check.py` | One order travels from PostgreSQL to Doris and is deleted again | `make cdc-test` |

Unit tests need no services and run in CI. Integration checks need a running lab. Data tests live in [dbt/](../dbt/README.md).

# Kiểm thử

| Đường dẫn | Kiểm tra | Lệnh |
|---|---|---|
| `unit/test_pipeline.py` | Xử lý sự kiện CDC, kiểm tra snapshot, lịch sử mô phỏng | `make test` |
| `unit/test_security.py` | Khóa được tạo, quy tắc cổng và quyền trong Compose, `.env.example` | `make test` |
| `integration/test_permissions.py` | Mỗi tài khoản database chỉ làm được đúng việc của mình | `make permissions` |
| `integration/cdc_check.py` | Một đơn đi từ PostgreSQL tới Doris rồi được xóa | `make cdc-test` |

Unit test không cần dịch vụ nào và chạy trong CI. Kiểm thử tích hợp cần lab đang chạy. Kiểm thử dữ liệu nằm ở [dbt/](../dbt/README.md).
