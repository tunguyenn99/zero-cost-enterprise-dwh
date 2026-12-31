# 10. Catalog cho Iceberg

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Project Nessie 0.102

![Đã chọn: Nessie. So sánh với: Polaris, Lakekeeper, Unity Catalog, Hive](../images/10-tools.vi.png)

## Kiến thức nền

**Catalog** trả lời một câu hỏi: "bản hiện hành của bảng này nằm ở đâu?". Mỗi lần Iceberg ghi, nó tạo một file metadata mới. Trong kho có thể có hàng chục file như vậy, và phải có nơi chỉ ra file nào đang đúng.

![Spark hỏi Nessie, Nessie chỉ tới file metadata hiện hành, file này liệt kê các file Parquet](../images/10-catalog.vi.svg)

Giống như thư viện: MinIO là các kệ sách, Iceberg là mục lục của từng cuốn, còn catalog là quầy tra cứu cho biết cuốn nào ở kệ nào.

<img src="../images/photo-card-catalog.jpg" width="480" alt="Tủ phiếu tra cứu ở thư viện: trong ngăn không có sách, chỉ có chỉ dẫn sách nằm ở đâu.">

*Tủ phiếu tra cứu ở thư viện: trong ngăn không có sách, chỉ có chỉ dẫn sách nằm ở đâu. Ảnh: [dfulmer](https://www.flickr.com/photos/28376044@N00/4350618884), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), đã thu nhỏ.*

**Nessie** thêm ý tưởng của Git. Mỗi thay đổi là một commit có thể xem lại. Bạn có thể tạo nhánh để thử thay đổi, kiểm tra xong mới gộp vào `main`, trong khi người đọc `main` không bị ảnh hưởng.

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Namespace | Nhóm các bảng, ở đây là `shop` |
| Commit | Một lần thay đổi được ghi lại |
| Branch / tag | Nhánh làm việc riêng / nhãn gắn vào một thời điểm |
| Iceberg REST | Chuẩn chung để công cụ nói chuyện với catalog qua HTTP |
| Phân quyền (access control) | Quy định ai được đọc hoặc sửa bảng nào |

**Dễ nhầm:** catalog này dành cho *máy* (Spark tìm file). Danh mục dữ liệu ở [ADR 13](../13-metadata-catalog/README.vi.md) dành cho *người* (tìm bảng, đọc ý nghĩa).

**Thử ngay:** sau `make cold` và `archive_orders`, mở http://localhost:19120 và xem lịch sử commit của nhánh `main`.

### Trong lab

![Lịch sử commit của nhánh main trong Nessie](../../screenshots/nessie.png)

*Lịch sử commit của nhánh main trong Nessie.*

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
