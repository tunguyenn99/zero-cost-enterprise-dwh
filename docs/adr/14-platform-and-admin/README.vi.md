# 14. Nền tảng, CI và công cụ quản trị

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, cần thay Kafka UI · **Công cụ:** Docker Compose, uv, GitHub Actions, Adminer, Kafka UI

![Đã chọn: Compose, uv, Actions, Adminer, Kafka UI. So sánh với: Kubernetes, Podman, Poetry, GitLab CI, Jenkins, CloudBeaver, Kafbat UI](../images/14-tools.vi.png)

## Kiến thức nền

Hồ sơ này gồm những thứ giúp project chạy được và giữ được chất lượng, dù không trực tiếp xử lý dữ liệu.

**Container** đóng gói một phần mềm cùng mọi thứ nó cần, như một hộp cơm đủ món: mang đi đâu cũng ăn được. Nhờ vậy bạn không phải tự cài PostgreSQL, Kafka hay Doris. **Docker Compose** mô tả nhiều container trong một file và bật chúng cùng nhau.

<img src="../images/photo-container-ship.jpg" width="480" alt="Thùng nào cũng cùng kích thước nên tàu và cần cẩu nào cũng chở được, bất kể bên trong là gì. Container phần mềm mượn ý tưởng này.">

*Thùng nào cũng cùng kích thước nên tàu và cần cẩu nào cũng chở được, bất kể bên trong là gì. Container phần mềm mượn ý tưởng này. Ảnh: [NOAA's National Ocean Service](https://www.flickr.com/photos/40322276@N04/5369581593), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), đã thu nhỏ.*

**Khóa thư viện:** nếu project chỉ ghi "cần pandas", máy bạn có thể cài bản khác máy tôi và lỗi chỉ xảy ra ở một nơi. File khóa (`uv.lock`) ghi đúng từng phiên bản để mọi máy giống nhau.

**CI/CD** là kiểm tra và phát hành tự động:

![Mỗi lần push sẽ chạy kiểm tra. Đạt trên main thì deploy metadata, lỗi thì dừng](../images/14-ci-cd.vi.svg)

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Image / container | Bản đóng gói / một bản đang chạy từ gói đó |
| Volume | Nơi giữ dữ liệu khi container bị tạo lại |
| Port | Cổng để truy cập dịch vụ, ví dụ 18088 cho Superset |
| Profile | Nhóm dịch vụ trong Compose, chỉ bật khi cần |
| `127.0.0.1` | Địa chỉ của chính máy bạn. Mở cổng ở đây thì máy khác không vào được |
| Lint | Tự động soát lỗi và cách viết mã |
| Runner | Máy chạy các bước CI |
| Secret | Thông tin mật như mật khẩu, không được đưa vào Git |

**Thử ngay:** chạy `make status` để xem các container, rồi chạy `make ci`. Đó chính là những bước GitHub chạy mỗi khi bạn push.

## Bối cảnh

25 dịch vụ trong `compose.yaml` phải khởi động giống nhau trên máy khác, theo từng nhóm vừa với 8 GB. Mỗi lần push đều phải được kiểm tra.

## So sánh

| Chạy dịch vụ | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Docker Compose** (chọn) | Một file. Profile chỉ bật nhóm cần dùng. Khóa được mount dạng file | Chỉ một máy, không tự chuyển sang máy khác khi lỗi |
| Kubernetes (kind, k3s) | Gần với production | Chiếm bộ nhớ mà dịch vụ dữ liệu cần, thêm nhiều khái niệm |
| Podman Compose | Không có daemon trung tâm, chạy được không cần root | Phải kiểm thử lại các tính năng như profile và điều kiện health |

| Thư viện Python | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **uv** (chọn) | Nhanh, khóa thư viện và cài đúng phiên bản Python | Mới hơn pip và Poetry |
| Poetry | Đã chín, tốt cho việc phát hành thư viện | Chậm hơn, quản lý phiên bản Python không đầy đủ bằng |
| pip với pip-tools | Gần chuẩn Python nhất | Nhiều bước thủ công hơn |

| CI | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **GitHub Actions** (chọn) | Nằm cạnh mã nguồn, miễn phí với runner chuẩn cho repo công khai | Gắn với GitHub |
| GitLab CI | Pipeline mạnh, tự vận hành được | Phải chuyển hoặc đồng bộ repo sang |
| Jenkins | Rất linh hoạt | Thêm một máy chủ phải chạy và vá lỗi |

| Giao diện quản trị | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Adminer** (chọn) | Một container nhỏ cho cả PostgreSQL và MySQL | Giao diện cơ bản |
| CloudBeaver | Trình soạn thảo tốt hơn, nhiều database hơn | Nặng hơn |
| **Kafka UI của Provectus** (chọn) | Xem được topic, message và connector | Mã nguồn không thay đổi từ tháng 7/2024 |
| Kafbat UI | Bản fork còn hoạt động, do nhóm phát triển chính ban đầu làm | Phải kiểm tra cấu hình trước khi chuyển |
| Redpanda Console | Xem message tốt | Cấu hình khác |

## Lí do chọn

- Nhờ profile của Compose mà nhiều công cụ như vậy chạy được trên máy 8 GB.
- `uv.lock` giúp lab và CI dùng cùng bộ thư viện.
- Repo đã ở trên GitHub nên không cần thêm dịch vụ để kiểm tra. Không dùng self-hosted runner vì repo công khai.

## Đánh đổi

- Bước deploy metadata chạy từ GitHub, nên OpenMetadata cần địa chỉ HTTPS công khai ([cách cài](../../../openmetadata/README.vi.md)).
- Kafka UI không còn bản vá bảo mật. Trong lab, nó chỉ được đọc và chỉ mở trên 127.0.0.1.

## Khi nào xem lại

Ngay bây giờ với Kafka UI: thử `ghcr.io/kafbat/kafka-ui`. Chỉ cân nhắc Kubernetes khi lab chạy trên nhiều máy.

Nguồn: [Compose profiles](https://docs.docker.com/compose/how-tos/profiles/), [uv](https://docs.astral.sh/uv/), [chi phí GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [Kafka UI của Provectus](https://github.com/provectus/kafka-ui), [Kafbat UI](https://github.com/kafbat/kafka-ui)
