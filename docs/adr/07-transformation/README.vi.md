# 07. Biến đổi dữ liệu

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** dbt Core 1.12, dbt-doris 1.0

## Bối cảnh

Bảng Bronze thô phải thành bảng Silver sạch và báo cáo Gold, có kiểm thử, tài liệu và thứ tự phụ thuộc rõ ràng.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **dbt Core 1.x** (chọn) | File SQL kèm kiểm thử, tài liệu và lineage. Adapter Doris nằm ngay trong repo của Doris | Bản lớn mới (2.0, viết lại bằng Rust) đang thay thế dần | Apache 2.0 |
| SQLMesh | Xem trước thay đổi rồi mới áp dụng, có môi trường ảo, lineage theo cột | Cũng hỗ trợ Doris, nhưng lineage trên OpenMetadata ở đây dựa vào manifest của dbt | Apache 2.0 |
| Dataform | Giống dbt, dễ dùng | Hướng tới BigQuery | Apache 2.0 |
| Job Spark | Ngôn ngữ lập trình đầy đủ | Nhiều mã hơn cho logic SQL đơn giản, dữ liệu phải ra khỏi Doris rồi quay lại | Apache 2.0 |
| Script SQL | Không phải cài gì | Tự làm thứ tự chạy, kiểm thử và tài liệu | Không có |

## Lí do chọn dbt

- Doris làm phần tính toán, dbt chỉ gửi SQL nên gần như không thêm tải.
- Một lệnh `dbt build` vừa tạo mô hình vừa kiểm thử. Kiểm thử lỗi sẽ chặn các mô hình phụ thuộc.
- Nhiều người biết dbt hơn SQLMesh, điều này quan trọng với project để học.
- OpenMetadata đọc mô tả và lineage thẳng từ manifest của dbt ([ADR 13](../13-metadata-catalog/README.vi.md)).

## Đánh đổi

- dbt Labs và Fivetran sáp nhập tháng 6/2026. Fivetran từng mua công ty làm ra SQLMesh và đã trao dự án này cho Linux Foundation vào tháng 3/2026. Hướng đi của cả hai có thể thay đổi.
- Adapter phải hỗ trợ một phiên bản dbt thì lab mới dùng được phiên bản đó.

## Khi nào xem lại

Khi dbt-doris hỗ trợ dbt 2.0, hoặc khi dòng 1.x ngừng được sửa lỗi. Nên thử SQLMesh đầu tiên vì công cụ này đã có engine Doris.

Nguồn: [repo dbt](https://github.com/dbt-labs/dbt), [dbt-doris](https://github.com/apache/doris/tree/master/extension/dbt-doris), [các engine của SQLMesh](https://github.com/SQLMesh/sqlmesh/blob/main/docs/integrations/overview.md), [SQLMesh về Linux Foundation](https://thenewstack.io/fivetran-donates-sqlmesh-lf/)
