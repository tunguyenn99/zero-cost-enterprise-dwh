# 09. Lưu trữ object

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, cần thay thế · **Công cụ:** MinIO (bản tháng 9/2025)

## Bối cảnh

File của Iceberg cần nơi lưu trữ tương thích S3, chạy trên một máy và miễn phí.

## So sánh

| Lựa chọn | Tình trạng ngày 31/12/2026 | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|---|
| **MinIO** (đang dùng) | Repo đã lưu trữ, không còn bảo trì | Đã cấu hình và kiểm thử trong lab | Không còn bản vá. Image đã mất khỏi Docker Hub | AGPL 3.0 |
| SeaweedFS | Còn hoạt động | Phát triển lâu năm, có cổng S3, tốt với nhiều file nhỏ | Phải hiểu nhiều vai trò (master, volume, filer) | Apache 2.0 |
| Garage | Còn hoạt động | Nhỏ, nhẹ, làm cho người tự vận hành | Chỉ hỗ trợ một phần nhỏ hơn của S3 API | AGPL 3.0 |
| RustFS | Còn hoạt động | Cách dùng gần MinIO nhất | Dự án còn non trẻ | Apache 2.0 |
| Thư mục trên máy | Luôn có sẵn | Không cần dịch vụ nào | Che mất cách truy cập S3 mà lab muốn minh họa | Không có |

## Lí do đã chọn MinIO

- Đây từng là lựa chọn quen thuộc để giả lập S3 trên máy, chỉ cần một container và có giao diện web.
- Policy cho phép tạo tài khoản Spark chỉ dùng được một đường dẫn trong một bucket ([setup.sh](../../../infra/minio/setup.sh)).

## Đánh đổi

- **Máy mới không chạy được `make cold` với cấu hình mặc định.** Ngày 31/12/2026, Docker Hub từ chối `minio/minio:RELEASE.2025-09-07T16-13-09Z` và `minio/mc:RELEASE.2025-08-13T08-35-41Z`. Máy đã có sẵn hai image vẫn chạy được.
- Không xóa hai image này trước khi thay xong. Để giữ một bản sao: `docker save minio/minio:RELEASE.2025-09-07T16-13-09Z minio/mc:RELEASE.2025-08-13T08-35-41Z -o minio.tar`.
- Lỗ hổng bảo mật phát hiện trong MinIO sẽ không được dự án gốc vá.

## Khi nào xem lại

Ngay bây giờ. Nên thử SeaweedFS trước: còn hoạt động, lâu năm nhất trong ba phương án thay thế và giấy phép thoáng. Đạt yêu cầu khi `archive_orders` chạy thành công, số dòng khớp, và tài khoản Spark bị từ chối ngoài `archive/warehouse`. Script tạo bucket và health check cũng phải sửa vì cả hai viết riêng cho MinIO.

Nguồn: [thông báo trên repo MinIO](https://github.com/minio/minio), [SeaweedFS](https://github.com/seaweedfs/seaweedfs), [Garage](https://garagehq.deuxfleurs.fr/), [RustFS](https://github.com/rustfs/rustfs)
