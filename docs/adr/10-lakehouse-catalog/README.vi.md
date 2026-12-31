# 10. Catalog cho Iceberg

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Project Nessie 0.102

## Bối cảnh

Iceberg cần catalog để ghi lại phiên bản hiện hành của từng bảng. Đây là catalog kỹ thuật, khác với danh mục dữ liệu cho người dùng ([ADR 13](../13-metadata-catalog/README.vi.md)).

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Nessie** (chọn) | Commit, nhánh và tag kiểu Git trên nhiều bảng. Image nhỏ, có giao diện web | Ít người đóng góp hơn Polaris. Cấu hình này chưa có phân quyền |
| Apache Polaris | Theo chuẩn Iceberg REST, phân quyền theo vai trò. Là dự án cấp cao nhất của Apache từ tháng 2/2026 | Cấu hình nhiều hơn: principal, role và grant |
| Lakekeeper | Dịch vụ Rust nhẹ, Iceberg REST, có phân quyền | Cần PostgreSQL, không có lịch sử kiểu Git |
| Unity Catalog | Quản lý cả bảng, file và model | Gắn chặt với hệ sinh thái Databricks và Delta |
| Hive Metastore | Hầu hết engine hỗ trợ từ lâu | Thiết kế cũ, cần database riêng |

Cả năm đều là mã nguồn mở theo giấy phép Apache 2.0.

## Lí do chọn Nessie

- Lịch sử commit cho thấy từng lần chạy lưu trữ, nên phiên bản của bảng dễ xem và dễ giải thích.
- Chỉ cần một container, kho dữ liệu nhúng sẵn bên trong.

## Đánh đổi

- Mọi tiến trình trên máy đều sửa được catalog vì chưa bật xác thực. Cổng chỉ mở trên 127.0.0.1.
- Lab chưa dùng tới nhánh, nên đang trả giá cho một tính năng mới chỉ để xem.
- Job Spark dùng API riêng của Nessie thay vì chuẩn Iceberg REST, nên sau này đổi catalog khó hơn.

## Khi nào xem lại

Khi nhiều đội dùng chung lake và cần phân quyền (thử Polaris). Bước đầu ít tốn công là chuyển job Spark sang cổng Iceberg REST của Nessie. Sau đó, đổi catalog chủ yếu chỉ là sửa cấu hình.

Nguồn: [Nessie](https://projectnessie.org/), [Iceberg REST của Nessie](https://projectnessie.org/guides/iceberg-rest/), [Polaris tốt nghiệp Apache Incubator](https://incubator.apache.org/projects/polaris.html), [Lakekeeper](https://github.com/lakekeeper/lakekeeper)
