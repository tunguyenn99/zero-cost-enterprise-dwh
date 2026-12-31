# 08. Table format for cold storage

[Tiếng Việt](#08-định-dạng-bảng-cho-lưu-trữ-lạnh)

**Status:** Accepted · **Tools:** Apache Iceberg 1.7

## Context

Orders older than 90 days are copied to cheap object storage. The copy must stay readable by other tools and must never be half-written.

## Comparison

| Option | Strengths | Weaknesses for this lab |
|---|---|---|
| **Iceberg** (chosen) | Open specification read by many engines, including Spark, Trino, Flink and Doris. Atomic snapshots | Needs a catalog. Old snapshots must be cleaned up |
| Delta Lake | Simple with Spark, no separate catalog required | Its ecosystem centres on Spark and Databricks |
| Apache Hudi | Designed for frequent upserts on the lake | More settings to tune. The archive never upserts |
| Plain Parquet | Simplest, read by everything | No transactions. A failed overwrite can leave mixed files |

All four are open source under Apache 2.0.

## Why Iceberg

- `archive_orders` replaces the whole table. With Iceberg, readers see the old or the new version, never a mix.
- Doris can read Iceberg, so cold data can later be queried next to hot data without copying it back.
- It is the format the Nessie catalog supports.

## Costs

- Iceberg needs a catalog and object storage, so three services exist for one archive table. For this data size, plain Parquet would be enough.
- Snapshots are not expired yet, so every run adds files.

## Revisit when

The archive needs frequent updates (test Hudi or Iceberg merge), or snapshot cleanup is added.

Sources: [Iceberg](https://iceberg.apache.org/), [Delta Lake](https://delta.io/), [Hudi](https://hudi.apache.org/)

# 08. Định dạng bảng cho lưu trữ lạnh

**Trạng thái:** Đã chọn · **Công cụ:** Apache Iceberg 1.7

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
