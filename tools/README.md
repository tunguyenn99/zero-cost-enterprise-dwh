# Tools

[Tiếng Việt](#công-cụ-hỗ-trợ)

`init_secrets.py` creates 18 random credentials in `.local/secrets`, one file per account. Run it with `make secrets`.

- It creates the full set or nothing, and never replaces existing files.
- It stops if the lab has data volumes but no credentials, because new passwords would not match the databases. Restore the original files first.
- It rejects files with unsafe permissions or reused values.

See [SECURITY.md](../SECURITY.md) (Vietnamese) for changing passwords and backups.

# Công cụ hỗ trợ

`init_secrets.py` tạo 18 khóa ngẫu nhiên trong `.local/secrets`, mỗi tài khoản một file. Chạy bằng `make secrets`.

- Script tạo đủ bộ hoặc không tạo gì, và không bao giờ thay file đã có.
- Script dừng lại nếu lab đã có volume dữ liệu nhưng thiếu khóa, vì mật khẩu mới sẽ không khớp với database. Hãy khôi phục bộ khóa cũ trước.
- Script từ chối file có quyền không an toàn hoặc giá trị bị dùng lại.

Xem [SECURITY.md](../SECURITY.md) để biết cách đổi mật khẩu và sao lưu.
