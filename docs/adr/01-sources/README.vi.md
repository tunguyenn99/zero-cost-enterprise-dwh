# 01. Cơ sở dữ liệu nguồn và dữ liệu mẫu

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** PostgreSQL 16, MySQL 8.4, Faker

## Bối cảnh

Lab mô phỏng một cửa hàng có hai hệ thống tách biệt: đơn hàng và khách hàng ở một nơi, sản phẩm và tồn kho (ERP) ở nơi khác. Lab cần nguồn có thể bắt thay đổi từ log, và dữ liệu an toàn để công khai.

## So sánh

| Cơ sở dữ liệu | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **PostgreSQL** (chọn, đơn hàng) | Có sẵn logical replication. Publication giới hạn CDC vào đúng một bảng | Replication slot không có ai đọc sẽ giữ WAL trên đĩa |
| **MySQL** (chọn, sản phẩm) | Phổ biến trong hệ thống bán lẻ và ERP. Đọc qua JDBC đơn giản | Thêm một database phải vận hành và bảo mật |
| MariaDB | Gần với MySQL, do cộng đồng phát triển | Đã khác dần MySQL, phải kiểm tra connector có hỗ trợ không |
| SQL Server, Oracle | Phổ biến ở doanh nghiệp lớn | Phần mềm độc quyền, image nặng hơn |

| Dữ liệu mẫu | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Faker** (chọn) | Thư viện Python nhỏ, giấy phép MIT, dễ điều khiển bằng mã | Giá trị ngẫu nhiên, muốn có xu hướng phải tự viết |
| Mimesis | Tương tự Faker, chú trọng tốc độ | Với 15.000 đơn thì tốc độ không phải vấn đề |
| SDV | Học quy luật từ bảng thật | Cần dữ liệu thật để học, và nặng hơn nhiều |
| Bộ dữ liệu công khai | Hành vi thật | Dữ liệu tĩnh, CDC không có gì để bắt |

## Lí do chọn

- Hai database khác nhau buộc lab giải cả hai bài toán thu nạp: bắt thay đổi và chạy theo lô.
- Publication của PostgreSQL cho tài khoản CDC chỉ thấy bảng `orders`, khớp với quy tắc phân quyền trong [SECURITY.md](../../../SECURITY.md).
- Faker tiếp tục ghi sau lần nạp đầu, nên CDC luôn có thay đổi để chuyển. Không có dữ liệu khách hàng thật.

## Đánh đổi

- Khi dừng CDC, PostgreSQL giữ lại WAL. Lab giới hạn ở 512 MB, slot vượt mức này phải nạp lại snapshot.
- Tăng trưởng, cao điểm cuối tuần và ngày sale là mô phỏng trong [generator.py](../../../dwh/generator.py). Không nên rút ra kết luận kinh doanh từ chúng.

## Khi nào xem lại

Khi có nguồn thật thay cho mô phỏng, hoặc trước khi hết hỗ trợ: PostgreSQL 16 vào tháng 11/2028, MySQL 8.4 vào tháng 4/2032.

Nguồn: [vòng đời PostgreSQL](https://endoflife.date/postgresql), [vòng đời MySQL](https://endoflife.date/mysql)
