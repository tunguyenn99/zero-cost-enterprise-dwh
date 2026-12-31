# 08. Định dạng bảng cho lưu trữ lạnh

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Apache Iceberg 1.7

![Đã chọn: Iceberg. So sánh với: Delta Lake, Hudi, Parquet](../images/08-tools.vi.png)

## Kiến thức nền

**Dữ liệu nóng và lạnh:** đơn tuần này được xem liên tục (nóng), đơn từ nửa năm trước hiếm khi được mở (lạnh). Dữ liệu lạnh thường được cất ở nơi lưu trữ rẻ hơn, như cất đồ ít dùng vào kho.

Để hiểu Iceberg, hãy đi từng lớp:

```
Bảng (Iceberg)       "bảng orders gồm file 1, 2, 3; bản hiện hành là số 7"
  File (Parquet)     dữ liệu thật, lưu theo cột, đã nén
    Nơi chứa (MinIO) chỗ đặt các file
```

- **Định dạng file** như Parquet quy định dữ liệu nằm trong *một* file ra sao.
- **Định dạng bảng** như Iceberg quy định *những file nào* hợp thành một bảng, tại từng thời điểm.

Thiếu lớp bảng thì sao? Giả sử job đang thay 10 file mà hỏng ở file thứ 6. Người đọc sẽ thấy 5 file mới lẫn 5 file cũ. Với Iceberg, người đọc vẫn thấy bản cũ cho tới khi bản mới ghi xong, rồi chuyển sang trong một bước.

![Ghi đè file thuần mà lỗi sẽ để lại lẫn lộn. Với Iceberg, người đọc vẫn ở bản hoàn chỉnh gần nhất](../images/08-atomic.vi.svg)

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Data lake | Kho chứa file đủ loại, rẻ và linh hoạt |
| Lakehouse | Data lake có thêm tính năng của kho dữ liệu, nhờ định dạng bảng |
| Snapshot | Một phiên bản của bảng tại một thời điểm |
| Time travel | Đọc lại bảng ở phiên bản cũ |
| Atomic (nguyên tử) | Thành công trọn vẹn hoặc không có gì thay đổi |
| Schema evolution | Thêm, đổi cột mà không phải ghi lại toàn bộ dữ liệu |

**Thử ngay:** xem ảnh [file dữ liệu](../../screenshots/minio-data.png) và [file metadata](../../screenshots/minio.png) của cùng một bảng. Dữ liệu là lớp Parquet, metadata là lớp Iceberg.

### Trong lab

![Các file dữ liệu Parquet của bảng trong MinIO](../../screenshots/minio-data.png)

*Các file dữ liệu Parquet của bảng trong MinIO.*

## Bối cảnh

Đơn trên 90 ngày được chép sang object storage giá rẻ. Bản chép phải đọc được bằng công cụ khác và không bao giờ ở trạng thái ghi dở.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Iceberg** (chọn) | Đặc tả mở, nhiều engine đọc được, gồm Spark, Trino, Flink và Doris. Snapshot nguyên tử | Cần catalog, phải dọn snapshot cũ |
| Delta Lake | Đơn giản khi dùng với Spark, không bắt buộc có catalog riêng | Hệ sinh thái xoay quanh Spark và Databricks |
| Apache Hudi | Thiết kế cho upsert thường xuyên trên lake | Nhiều tham số phải chỉnh, mà phần lưu trữ không hề upsert |
| Parquet thuần | Đơn giản nhất, công cụ nào cũng đọc được | Không có giao dịch, ghi đè lỗi có thể để lại file lẫn lộn |

Cả bốn đều là mã nguồn mở theo giấy phép Apache 2.0.

## Lí do chọn Iceberg

- `archive_orders` thay toàn bộ bảng. Với Iceberg, người đọc thấy bản cũ hoặc bản mới, không bao giờ thấy lẫn lộn.
- Doris đọc được Iceberg, nên sau này có thể truy vấn dữ liệu lạnh cạnh dữ liệu nóng mà không phải chép ngược lại.
- Đây là định dạng mà catalog Nessie hỗ trợ.

## Đánh đổi

- Iceberg cần catalog và object storage, tức là ba dịch vụ cho một bảng lưu trữ. Với lượng dữ liệu này, Parquet thuần đã đủ.
- Chưa dọn snapshot cũ, nên mỗi lần chạy lại thêm file.

## Khi nào xem lại

Khi phần lưu trữ cần cập nhật thường xuyên (thử Hudi hoặc lệnh merge của Iceberg), hoặc khi thêm bước dọn snapshot.

Nguồn: [Iceberg](https://iceberg.apache.org/), [Delta Lake](https://delta.io/), [Hudi](https://hudi.apache.org/)
