# 07. Biến đổi dữ liệu

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** dbt Core 1.12, dbt-doris 1.0

![Đã chọn: dbt. So sánh với: SQLMesh, Dataform, Spark](../images/07-tools.vi.png)

## Kiến thức nền

**Biến đổi dữ liệu** là biến dữ liệu thô thành dữ liệu dùng được: sửa cách viết, ghép bảng, tính chỉ số. **dbt** cho phép làm việc đó bằng các file SQL. Bạn chỉ viết câu `SELECT` mô tả kết quả mong muốn, dbt lo tạo bảng hoặc view và chạy đúng thứ tự.

Ví dụ rút gọn từ mô hình `order_details`:

```sql
select o.order_id, o.amount, lower(trim(o.status)) as status, p.category
from {{ source('bronze','orders') }} o
left join {{ ref('products') }} p on o.product_id = p.product_id
```

- `source(...)` trỏ tới bảng thô.
- `ref(...)` trỏ tới một mô hình khác. Nhờ `ref`, dbt biết phải tạo `products` trước `order_details`.
- `lower(trim(...))` đưa " Paid" và "PAID" về cùng một giá trị `paid`.

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Model | Một file SQL, tạo ra một bảng hoặc view |
| View | Câu truy vấn được lưu lại, mỗi lần đọc sẽ tính lại. Lab dùng view cho mọi mô hình |
| Table | Kết quả được ghi hẳn xuống đĩa, đọc nhanh nhưng phải làm mới |
| Test | Kiểm tra tự động, ví dụ "mã đơn không được trùng" |
| Lineage | Sơ đồ cho biết bảng nào được tạo từ bảng nào |
| Manifest | File dbt sinh ra, mô tả toàn bộ dự án |
| Data mart | Bảng làm sẵn cho một nhu cầu, như các bảng Gold |

**Thử ngay:** mở [order_details.sql](../../../dbt/models/silver/order_details.sql), rồi chạy `make models` và đọc danh sách mô hình, kiểm thử theo thứ tự dbt đã chạy.

### Trong lab

![Lineage do dbt Docs vẽ: mỗi ref() thành một mũi tên](../../screenshots/dbt.png)

*Lineage do dbt Docs vẽ: mỗi ref() thành một mũi tên.*

![Trang tài liệu của mô hình customer_segments](../../screenshots/dbt-lineage.png)

*Trang tài liệu của mô hình customer_segments.*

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
