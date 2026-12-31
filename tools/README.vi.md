# Công cụ hỗ trợ

[English](README.md) · **Tiếng Việt**

`init_secrets.py` tạo 27 khóa ngẫu nhiên trong `.local/secrets`, mỗi tài khoản một file. Chạy bằng `make secrets`.

- Lab mới nhận đủ bộ hoặc không nhận gì. Lab từ bản cũ chỉ được bổ sung những khóa mới có. File đã có không bao giờ bị thay.
- Script dừng lại nếu lab đã có volume dữ liệu nhưng thiếu khóa, vì mật khẩu mới sẽ không khớp với database. Hãy khôi phục bộ khóa cũ trước.
- Script từ chối file có quyền không an toàn hoặc giá trị bị dùng lại.

Xem [SECURITY.md](../SECURITY.md) để biết cách đổi mật khẩu và sao lưu.
