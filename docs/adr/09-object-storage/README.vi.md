# 09. Lưu trữ object

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, cần thay thế · **Công cụ:** MinIO (bản tháng 9/2025)

![Đã chọn: MinIO. So sánh với: SeaweedFS, Garage, RustFS](../images/09-tools.vi.png)

## Kiến thức nền

**Object storage** là cách lưu file qua mạng bằng tên, không phải ổ đĩa gắn vào máy. Nó giống dịch vụ gửi đồ: bạn đưa món đồ và nhận một mã, khi cần thì đưa mã ra lấy.

<img src="../images/photo-lockers.jpg" width="480" alt="Tủ gửi đồ có đánh số: bạn chỉ cần nhớ số tủ. Trong object storage, con số đó gọi là key.">

*Tủ gửi đồ có đánh số: bạn chỉ cần nhớ số tủ. Trong object storage, con số đó gọi là key. Ảnh: [allynfolksjr](https://www.flickr.com/photos/8070778@N02/45137714295), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), đã thu nhỏ.*

| | Ổ đĩa thường | Object storage |
|---|---|---|
| Truy cập | Đường dẫn trên máy | Gọi qua HTTP |
| Sửa một phần file | Được | Thường phải ghi lại cả object |
| Mở rộng | Giới hạn bởi máy | Có thể trải trên nhiều máy |
| Hợp với | Hệ điều hành, database | File dữ liệu lớn, ảnh, bản sao lưu |

**S3** là dịch vụ object storage của Amazon. Cách gọi của nó phổ biến tới mức nhiều phần mềm khác làm theo, gọi là **tương thích S3**. Nhờ vậy lab dùng MinIO trên máy thay cho S3 thật. Lên đám mây thì phần lớn mã giữ nguyên, chủ yếu đổi địa chỉ và khóa.

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Bucket | Ngăn chứa lớn nhất, ở đây là `archive` |
| Object | Một file kèm thông tin mô tả |
| Key | Tên đầy đủ của object. Dấu `/` trông như thư mục nhưng chỉ là một phần của tên |
| Access key / secret key | Cặp tên đăng nhập và mật khẩu dành cho chương trình |
| Policy | Luật quy định tài khoản nào được làm gì, ở đâu |

**Thử ngay:** trên máy đã có sẵn image MinIO, chạy `make cold` rồi mở http://localhost:19001 để xem bucket `archive`. Sau khi chạy `archive_orders`, các file Parquet sẽ xuất hiện trong đó.

### Trong lab

![Các file metadata của Iceberg trên trang web MinIO. Mỗi dòng là một object](../../screenshots/minio.png)

*Các file metadata của Iceberg trên trang web MinIO. Mỗi dòng là một object.*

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
