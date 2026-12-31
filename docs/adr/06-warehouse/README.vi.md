# 06. Kho dữ liệu phân tích

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Apache Doris 4.1

![Đã chọn: Doris. So sánh với: ClickHouse, StarRocks, DuckDB, PostgreSQL, BigQuery, Snowflake](../images/06-tools.vi.png)

## Kiến thức nền

**Kho dữ liệu (data warehouse)** là database dành riêng cho phân tích, gom dữ liệu từ nhiều nguồn về một chỗ. Ở đây, đơn hàng từ PostgreSQL và sản phẩm từ MySQL gặp nhau, nên mới trả lời được "ngành hàng nào bán chạy nhất?".

| | OLTP (PostgreSQL, MySQL) | OLAP (Doris) |
|---|---|---|
| Dùng cho | Ứng dụng bán hàng | Báo cáo, phân tích |
| Câu hỏi điển hình | "Đơn 1001 ở trạng thái nào?" | "Doanh thu mỗi tháng theo ngành hàng?" |
| Đọc mỗi lần | Vài dòng, nhiều cột | Rất nhiều dòng, vài cột |
| Cách lưu | Theo dòng | Theo cột |

**Lưu theo cột** là lí do kho phân tích nhanh. Muốn cộng doanh thu, máy chỉ đọc cột `amount` và bỏ qua các cột khác. Giá trị cùng cột cũng giống nhau hơn nên nén được nhỏ hơn.

![Để cộng một cột, lưu theo dòng đọc 12 ô, lưu theo cột chỉ đọc 3 ô](../images/06-row-column.vi.svg)

Lab chia kho thành ba tầng, gọi là **kiến trúc medallion**:

| Tầng | Giống như | Ví dụ |
|---|---|---|
| **Bronze** | Nguyên liệu vừa nhập về | Đơn hàng y như ở nguồn |
| **Silver** | Nguyên liệu đã rửa, đã cắt | Trạng thái viết thống nhất, ghép thêm tên sản phẩm và thành phố |
| **Gold** | Món đã nấu xong | Doanh thu theo ngày, nhóm khách hàng |

![Bronze giữ dòng thô, Silver làm sạch và ghép, Gold tổng hợp. Giá trị minh họa](../images/06-medallion.vi.svg)

Giữ Bronze thô giúp làm lại Silver và Gold khi phát hiện công thức sai, không phải lấy lại từ nguồn.

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Unique Key | Kiểu bảng Doris chỉ giữ một dòng cho mỗi khóa. Ghi đơn 1001 lần hai sẽ thay dòng cũ |
| Merge-on-write | Xử lý trùng ngay khi ghi, nên lúc đọc không phải xử lý nữa |
| FE / BE | Hai phần của Doris: FE nhận câu SQL và lập kế hoạch, BE lưu và tính toán |

**Thử ngay:** sau `make demo`, chạy `make check` để so doanh thu Gold với Bronze. Nếu hai số bằng nhau, các bước biến đổi không làm rơi đồng nào.

### Trong lab

![Truy vấn trên gold.daily_sales ở trang web của Doris](../../screenshots/doris.png)

*Truy vấn trên gold.daily_sales ở trang web của Doris.*

## Bối cảnh

Kho nhận liên tục lệnh thêm, sửa, xóa và cùng lúc phục vụ dashboard. Công cụ BI và dbt phải kết nối dễ dàng.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **Doris** (chọn) | Bảng Unique Key áp dụng cập nhật ngay khi ghi. Dùng được với client MySQL. Dự án tự phát hành adapter dbt | Cộng đồng nhỏ hơn ClickHouse. Tiến trình frontend và backend tốn nhiều bộ nhớ | Apache 2.0 |
| ClickHouse | Quét dữ liệu rất nhanh, cộng đồng lớn, cũng có giao diện MySQL | `ReplacingMergeTree` loại dòng trùng ở nền, không biết trước lúc nào, nên muốn đếm đúng phải dùng `FINAL` hoặc cách tương tự | Apache 2.0 |
| StarRocks | Cùng gốc với Doris. Bảng Primary Key cập nhật theo thời gian thực | Nặng tương đương, không có lợi ích rõ so với Doris ở đây | Apache 2.0 |
| DuckDB | Không cần máy chủ, rất nhẹ, xuất sắc trên một máy | Chạy trong một tiến trình, nên luồng ghi và công cụ BI khó dùng chung | MIT |
| PostgreSQL | Bớt một database phải học | Lưu theo dòng nên tổng hợp dữ liệu lớn chậm | PostgreSQL |
| BigQuery, Snowflake | Không phải vận hành máy chủ | Dịch vụ đám mây trả phí, trái mục tiêu miễn phí và chạy cục bộ | Độc quyền |

## Lí do chọn Doris

- Đơn hàng đổi trạng thái thường xuyên. Với merge-on-write, câu truy vấn luôn thấy bản mới nhất của mỗi đơn mà không cần cú pháp riêng, nên doanh thu khớp với nguồn.
- Một cổng tương thích MySQL phục vụ được PyMySQL, Spark, Superset và Power BI.
- Tách tài khoản theo vai trò và theo tầng chỉ bằng lệnh GRANT.

## Đánh đổi

- Doris là một trong những dịch vụ tốn bộ nhớ nhất lab: 2,6 GB khi đo ngày 31/12/2026. Máy 8 GB phải bật các dịch vụ khác theo nhóm.
- Mỗi bảng một bản sao và một bucket: đủ cho lab, không phải phép đo hiệu năng. ADR này không khẳng định gì về tốc độ vì chưa chạy benchmark.

## Khi nào xem lại

Khi chỉ một người dùng dữ liệu và bỏ streaming (DuckDB đơn giản hơn nhiều), hoặc khi dữ liệu chủ yếu là sự kiện chỉ ghi thêm (nên thử ClickHouse).

Nguồn: [cập nhật dữ liệu trong Doris](https://doris.apache.org/docs/4.x/data-operate/update/update-overview/), [giao thức MySQL của Doris](https://doris.apache.org/docs/4.x/connection-integration/mysql-proto/), [ClickHouse ReplacingMergeTree](https://clickhouse.com/docs/engines/table-engines/mergetree-family/replacingmergetree), [giao diện MySQL của ClickHouse](https://clickhouse.com/docs/interfaces/mysql), [giới thiệu StarRocks](https://docs.starrocks.io/docs/introduction/StarRocks_intro/)
