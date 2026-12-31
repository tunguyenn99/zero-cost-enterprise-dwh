# 13. Danh mục dữ liệu

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** OpenMetadata 2.1

## Bối cảnh

Người dùng cần tìm bảng, đọc ý nghĩa và xem dữ liệu tới từ đâu. CI phải đưa được những thông tin này lên từ repo.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **OpenMetadata** (chọn) | Gồm máy chủ, database và công cụ tìm kiếm, không cần Kafka. Có connector cho Doris và dbt | Vẫn nặng: khoảng 2,5 GB trong lab | Apache 2.0 |
| DataHub | Truyền thay đổi metadata theo luồng, cộng đồng lớn | Cần thêm Kafka. Bản quickstart yêu cầu 8 GB RAM và 2 GB swap, vượt khả năng của lab | Apache 2.0 |
| Apache Atlas | Quản trị và phân loại dữ liệu đã chín | Ra đời từ Hadoop, cần các dịch vụ mà lab không có | Apache 2.0 |
| Amundsen | Tìm bảng đơn giản | Repo đã bị lưu trữ trong năm 2026 | Apache 2.0 |
| Chỉ dùng dbt Docs | Trang tĩnh, không cần máy chủ | Chỉ có phần dbt, không có người phụ trách, tìm kiếm liên hệ thống hay API | Apache 2.0 |

## Lí do chọn OpenMetadata

- Trong bảng trên, đây là danh mục đầy đủ duy nhất chạy vừa cạnh Doris trên máy 8 GB, khi đã tắt các dịch vụ khác.
- Mô tả vẫn nằm trong file dbt, danh mục được nạp từ đó, nên chỉ phải sửa ở một nơi.
- Một [image](../../../openmetadata/README.vi.md) dùng để nạp metadata cho cả lab và CI, không cần thêm một Airflow thứ hai.

## Đánh đổi

- Không chạy được cùng lúc với Kafka, Airflow và Superset trên máy này.
- Khuyến nghị cấu hình chính thức cao hơn mức lab cấp (riêng công cụ tìm kiếm đã là 8 GiB), nên khởi động sẽ chậm.
- Kết quả kiểm thử dbt chưa được đưa lên.
- Elasticsearch 9.3 theo đúng khuyến nghị của OpenMetadata nhưng đã hết hỗ trợ từ tháng 8/2026.

## Khi nào xem lại

Khi OpenMetadata khuyến nghị bản Elasticsearch mới hơn, hoặc khi cần sự kiện metadata theo thời gian thực (thử DataHub trên máy lớn hơn).

Nguồn: [yêu cầu của OpenMetadata](https://docs.open-metadata.org/latest/deployment/minimum-requirements), [DataHub quickstart](https://docs.datahub.com/docs/quickstart), [Amundsen](https://github.com/amundsen-io/amundsen), [vòng đời Elasticsearch](https://endoflife.date/elasticsearch)
