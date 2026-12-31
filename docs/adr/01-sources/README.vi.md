# 01. Cơ sở dữ liệu nguồn và dữ liệu mẫu

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** PostgreSQL 16, MySQL 8.4, Faker

![Đã chọn: PostgreSQL, MySQL, Faker. So sánh với: MariaDB, Oracle](../images/01-tools.vi.png)

## Kiến thức nền

**Cơ sở dữ liệu nguồn** là nơi ứng dụng ghi dữ liệu hằng ngày. Khi bạn đặt một đơn trên web, ứng dụng thêm một dòng vào bảng `orders`. Dòng đó là điểm khởi đầu của mọi thứ trong project này.

Loại database này gọi là **OLTP** (xử lý giao dịch). Nó giỏi đọc và ghi từng dòng thật nhanh: tạo đơn số 1001, đổi đơn 1001 sang đã thanh toán. Câu hỏi kiểu "doanh thu 6 tháng theo ngành hàng" thì khác: phải quét rất nhiều dòng, và có thể làm chậm web đang bán hàng. Vì vậy người ta chép dữ liệu sang một kho riêng để phân tích ([ADR 06](../06-warehouse/README.vi.md)).

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Bảng, dòng, cột | Như một sheet Excel: mỗi dòng là một đơn, mỗi cột là một thông tin |
| Khóa chính (primary key) | Cột xác định duy nhất một dòng, ví dụ `order_id` |
| Giao dịch (transaction) | Nhóm thao tác phải thành công hết hoặc hủy hết |
| ERP | Phần mềm quản lý nội bộ của công ty: hàng hóa, tồn kho, kế toán |
| WAL (PostgreSQL), binlog (MySQL) | Nhật ký ghi lại mọi thay đổi. CDC đọc từ đây |

**Thử ngay:** chạy `make sources` và `make adminer`, mở http://localhost:18081, vào bảng `orders` rồi tải lại trang vài lần. Đơn mới xuất hiện vì Faker đang đóng vai khách mua hàng.

### Trong lab

![Bảng orders trong PostgreSQL, mở bằng Adminer](../../screenshots/postgresql.png)

*Bảng orders trong PostgreSQL, mở bằng Adminer.*

![Bảng products trong MySQL, mở bằng Adminer](../../screenshots/mysql.png)

*Bảng products trong MySQL, mở bằng Adminer.*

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
