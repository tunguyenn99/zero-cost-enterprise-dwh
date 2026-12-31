# Tools

[Tiếng Việt](#công-cụ-hỗ-trợ)

`init_secrets.py` creates 27 random credentials in `.local/secrets`, one file per account. Run it with `make secrets`.

- A new lab gets the full set or nothing. A lab from an earlier version receives only the credentials added since. Existing files are never replaced.
- It stops if the lab has data volumes but no credentials, because new passwords would not match the databases. Restore the original files first.
- It rejects files with unsafe permissions or reused values.

See [SECURITY.md](../SECURITY.md) (Vietnamese) for changing passwords and backups.

# Công cụ hỗ trợ

`init_secrets.py` tạo 27 khóa ngẫu nhiên trong `.local/secrets`, mỗi tài khoản một file. Chạy bằng `make secrets`.

- Lab mới nhận đủ bộ hoặc không nhận gì. Lab từ bản cũ chỉ được bổ sung những khóa mới có. File đã có không bao giờ bị thay.
- Script dừng lại nếu lab đã có volume dữ liệu nhưng thiếu khóa, vì mật khẩu mới sẽ không khớp với database. Hãy khôi phục bộ khóa cũ trước.
- Script từ chối file có quyền không an toàn hoặc giá trị bị dùng lại.

Xem [SECURITY.md](../SECURITY.md) để biết cách đổi mật khẩu và sao lưu.
