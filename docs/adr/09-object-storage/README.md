# 09. Object storage

[Tiếng Việt](#09-lưu-trữ-object)

**Status:** Accepted, replacement needed · **Tools:** MinIO (September 2025 release)

## Context

Iceberg files need S3-compatible storage that runs on one machine at no cost.

## Comparison

| Option | State on 31 December 2026 | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|---|
| **MinIO** (in use) | Repository archived, no longer maintained | Already configured and tested here | No fixes. Images are gone from Docker Hub | AGPL 3.0 |
| SeaweedFS | Active | Long history, S3 gateway, good with many small files | Several roles to understand (master, volume, filer) | Apache 2.0 |
| Garage | Active | Small and light, made for self-hosting | Supports a smaller part of the S3 API | AGPL 3.0 |
| RustFS | Active | Closest to MinIO in use | Young project | Apache 2.0 |
| Local folder | Always available | No service at all | Hides S3 access, which the lab wants to show | None |

## Why MinIO was chosen

- It was the usual S3 stand-in for local work, with one container and a web console.
- Its policies allow a Spark account limited to one path in one bucket ([setup.sh](../../../infra/minio/setup.sh)).

## Costs

- **A new machine cannot run `make cold` with the default settings.** On 31 December 2026, Docker Hub refused `minio/minio:RELEASE.2025-09-07T16-13-09Z` and `minio/mc:RELEASE.2025-08-13T08-35-41Z`. Machines that already hold both images still work.
- Do not delete those images before the replacement is done. To keep a copy: `docker save minio/minio:RELEASE.2025-09-07T16-13-09Z minio/mc:RELEASE.2025-08-13T08-35-41Z -o minio.tar`.
- Security problems found in MinIO will not be fixed upstream.

## Revisit when

Now. Test SeaweedFS first: it is active, has the longest record of the three replacements and uses a permissive licence. It passes if `archive_orders` succeeds, row counts match, and the Spark account is refused outside `archive/warehouse`. The bucket setup script and health check must change too, because both are specific to MinIO.

Sources: [MinIO repository notice](https://github.com/minio/minio), [SeaweedFS](https://github.com/seaweedfs/seaweedfs), [Garage](https://garagehq.deuxfleurs.fr/), [RustFS](https://github.com/rustfs/rustfs)

# 09. Lưu trữ object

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
