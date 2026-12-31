# 04. Xử lý theo lô

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Apache Spark 3.5 (chế độ local)

## Bối cảnh

Có hai việc chạy theo lô: chép sản phẩm từ MySQL sang Doris mỗi giờ, và lưu trữ đơn trên 90 ngày sang Iceberg.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Spark** (chọn) | Tích hợp Iceberg và Nessie đã chín. Cùng một mã chạy được trên một máy hoặc cụm | JVM khởi động lâu và tốn bộ nhớ so với lượng dữ liệu nhỏ này |
| Polars hoặc DuckDB | Nhanh trên một máy, cài đặt nhẹ | Ghi Iceberg với catalog Nessie chưa đầy đủ bằng |
| Trino | SQL trên nhiều database và Iceberg | Máy chủ phải bật liên tục, hợp với truy vấn hơn là job định kỳ |
| Flink batch | Một engine cho cả streaming và batch | Job lưu trữ cần thêm connector và cấu hình catalog |
| Python thuần | Đủ dùng cho 100 sản phẩm | Không ghi được Iceberg, phải viết lại khi dữ liệu lớn lên |

## Lí do chọn Spark

- Job lưu trữ là yếu tố quyết định: Spark tạo, thay và đọc lại bảng Iceberg qua Nessie chỉ với vài dòng SQL.
- Dùng luôn Spark cho sản phẩm để không thêm engine thứ hai, đồng thời minh họa cách nạp JDBC vào kho thường gặp.
- Chế độ local chạy ngay trong container Airflow, không phải vận hành cụm.

## Đánh đổi

- Với 100 sản phẩm thì Spark quá lớn, một script Python ngắn sẽ nhanh hơn. Lựa chọn này để học, không phải vì hiệu năng.
- Image Airflow phải chứa Java và Spark, kèm ba file JAR cần kiểm tra checksum.

## Khi nào xem lại

Khi phần lưu trữ không cần Iceberg nữa, hoặc khi thời gian khởi động Spark là phần chậm nhất. Spark 3.5 được hỗ trợ tới tháng 11/2027.

Nguồn: [vòng đời Spark](https://endoflife.date/apache-spark), [Iceberg với Nessie](https://projectnessie.org/guides/iceberg-rest/)
