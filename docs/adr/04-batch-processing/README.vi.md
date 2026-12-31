# 04. Xử lý theo lô

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Apache Spark 3.5 (chế độ local)

![Đã chọn: Spark. So sánh với: Polars, DuckDB, Trino, Flink, Python](../images/04-tools.vi.png)

## Kiến thức nền

**Xử lý theo lô (batch)** là gom dữ liệu lại rồi xử lý một lượt theo lịch, giống giặt đồ: gom đủ một mẻ rồi mới giặt. Cách này đơn giản và dễ chạy lại khi lỗi, đổi lại dữ liệu không tức thì.

<img src="../images/photo-laundromat.jpg" width="480" alt="Xử lý theo lô giống giặt đồ: đợi đủ một mẻ rồi giặt cả mẻ.">

*Xử lý theo lô giống giặt đồ: đợi đủ một mẻ rồi giặt cả mẻ. Ảnh: [rick](https://www.flickr.com/photos/35034361412@N01/2285688554), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), đã thu nhỏ.*

**Spark** là công cụ xử lý dữ liệu lớn. Ý tưởng chính là chia để trị: cắt dữ liệu thành nhiều phần, nhiều máy (hoặc nhiều nhân CPU) cùng làm, rồi gộp kết quả. Lab chạy Spark trên một máy với hai luồng, nhưng cùng cách viết đó dùng được trên cụm nhiều máy.

![Spark chia bảng thành nhiều phần, xử lý song song rồi gộp kết quả](../images/04-split-work.vi.svg)

Một job batch thường có ba bước, gọi là **ETL**:

```
Extract (lấy)      -> đọc bảng products từ MySQL
Transform (biến đổi) -> chọn đúng cột cần dùng
Load (nạp)         -> ghi vào bronze.products trong Doris
```

Nếu nạp dữ liệu thô vào kho trước rồi mới biến đổi bên trong kho thì gọi là **ELT**. Lab chủ yếu theo ELT: Spark chỉ chép, còn phần biến đổi để dbt làm ([ADR 07](../07-transformation/README.vi.md)).

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Job | Một lần chạy xử lý từ đầu tới cuối |
| DataFrame | Bảng dữ liệu trong chương trình, giống bảng Excel nhưng được chia phần |
| Partition | Một phần dữ liệu, mỗi luồng xử lý một phần |
| JDBC | Cách chuẩn để chương trình Java kết nối database |
| Full load / incremental | Chép lại cả bảng / chỉ chép phần mới |

**Thử ngay:** chạy `make batch`, mở Airflow ở http://localhost:18080, bật và chạy `products_hourly`, rồi đọc log của task `spark_load`.

### Trong lab

![Job products_hourly đã chạy xong trong Spark History Server](../../screenshots/spark.png)

*Job products_hourly đã chạy xong trong Spark History Server.*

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
