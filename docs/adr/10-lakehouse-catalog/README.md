# 10. Iceberg catalog

[Tiếng Việt](#10-catalog-cho-iceberg)

**Status:** Accepted · **Tools:** Project Nessie 0.102

## Context

Iceberg needs a catalog that records which version of a table is current. A technical catalog like this is different from a data catalog for people ([record 13](../13-metadata-catalog/README.md)).

## Comparison

| Option | Strengths | Weaknesses for this lab |
|---|---|---|
| **Nessie** (chosen) | Git-style commits, branches and tags across tables. Small image, web UI | Smaller contributor group than Polaris. No access control in this setup |
| Apache Polaris | Iceberg REST standard with role-based access. Apache top-level project since February 2026 | More setup: principals, roles and grants |
| Lakekeeper | Light Rust service, Iceberg REST, access control | Needs PostgreSQL. No Git-style history |
| Unity Catalog | Covers tables, files and models | Closely tied to the Databricks and Delta ecosystem |
| Hive Metastore | Long supported by most engines | Old design, needs its own database |

The first four are open source under Apache 2.0, as is Hive.

## Why Nessie

- The commit history shows each archive run, which makes table versions easy to see and explain.
- It runs as one container with an embedded store.

## Costs

- Any process on the machine can change the catalog, because authentication is off. The port is bound to 127.0.0.1 only.
- Branches are not used yet, so the lab pays for a feature it only displays.
- The Spark job uses Nessie's own API instead of the Iceberg REST standard, which makes a later change of catalog harder.

## Revisit when

Several teams share the lake and need permissions (test Polaris). A cheap first step is to switch the Spark job to Nessie's Iceberg REST endpoint. After that, changing catalogs is mostly configuration.

Sources: [Nessie](https://projectnessie.org/), [Nessie Iceberg REST](https://projectnessie.org/guides/iceberg-rest/), [Polaris graduation](https://incubator.apache.org/projects/polaris.html), [Lakekeeper](https://github.com/lakekeeper/lakekeeper)

# 10. Catalog cho Iceberg

**Trạng thái:** Đã chọn · **Công cụ:** Project Nessie 0.102

## Bối cảnh

Iceberg cần catalog để ghi lại phiên bản hiện hành của từng bảng. Đây là catalog kỹ thuật, khác với danh mục dữ liệu cho người dùng ([ADR 13](../13-metadata-catalog/README.md)).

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
