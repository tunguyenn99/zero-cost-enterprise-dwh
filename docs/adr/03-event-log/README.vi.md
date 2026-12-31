# 03. Log sự kiện và consumer

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, cần nâng phiên bản · **Công cụ:** Apache Kafka 3.9, consumer Python

![Đã chọn: Kafka, Consumer. So sánh với: Redpanda, Pulsar, NATS](../images/03-tools.vi.png)

## Kiến thức nền

**Kafka là một log sự kiện**: một cuốn sổ chỉ viết thêm vào cuối, không tẩy xóa. Bên gửi viết sự kiện vào sổ, bên nhận đọc theo tốc độ của mình.

Vì sao cần đứng giữa? Giả sử nguồn gửi thẳng cho kho mà kho đang tắt để bảo trì, sự kiện sẽ mất. Có Kafka ở giữa, sự kiện nằm chờ trong sổ, kho bật lại thì đọc tiếp. Nhiều bên cũng đọc được cùng một cuốn sổ: kho dữ liệu, hệ thống gửi email, hệ thống chống gian lận.

![Topic Kafka là danh sách đánh số. Bên ghi thêm vào cuối, mỗi bên đọc nhớ vị trí riêng](../images/03-log.vi.svg)

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Topic | Một cuốn sổ cho một chủ đề, ở đây là thay đổi của bảng `orders` |
| Producer / consumer | Bên viết vào sổ / bên đọc sổ |
| Offset | Số thứ tự của sự kiện, cho biết đã đọc tới đâu |
| Broker | Máy chủ Kafka giữ các topic |
| Partition | Topic được chia thành nhiều phần để đọc song song. Thứ tự chỉ được bảo đảm trong từng phần |
| Kafka Connect | Bộ khung chạy các connector có sẵn, ví dụ Debezium |
| At-least-once | Mỗi sự kiện được xử lý ít nhất một lần, nên có thể bị lặp khi lỗi |

Consumer của lab ghi vào Doris **trước**, rồi mới lưu offset. Nếu hỏng ở giữa, nó đọc lại vài sự kiện đã ghi. Điều này không gây sai số vì ghi lại đơn 1001 lần nữa vẫn ra đúng một đơn 1001. Tính chất "làm lại nhiều lần vẫn ra một kết quả" gọi là **idempotent**, rất quan trọng khi làm dữ liệu.

**Thử ngay:** chạy `make kafka`, mở Kafka UI ở http://localhost:18082, vào topic `shop.public.orders`, mở một message và tìm phần `before`, `after`, `op`.

### Trong lab

![Các sự kiện thay đổi của đơn hàng trong Kafka UI. Mỗi dòng có một offset riêng](../../screenshots/kafka-messages.png)

*Các sự kiện thay đổi của đơn hàng trong Kafka UI. Mỗi dòng có một offset riêng.*

## Bối cảnh

Luồng CDC B cần một nơi giữ sự kiện thay đổi theo đúng thứ tự và cho consumer đọc lại sau khi lỗi.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **Apache Kafka** (chọn) | Debezium ưu tiên hỗ trợ. Chạy một node ở chế độ KRaft, không cần ZooKeeper | Tốn bộ nhớ của JVM | Apache 2.0 |
| Redpanda | Dùng giao thức Kafka, một file chạy C++, không cần JVM | Repo mã nguồn công khai đã bị lưu trữ | Redpanda Community Edition License |
| Apache Pulsar | Tách phần phục vụ khỏi phần lưu trữ, hỗ trợ nhiều tenant | Cần broker, BookKeeper và kho metadata, quá nhiều cho một máy | Apache 2.0 |
| NATS JetStream | Rất nhỏ và đơn giản | Không dùng giao thức Kafka nên Kafka Connect không dùng được | Apache 2.0 |

| Nạp từ Kafka vào Doris | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Consumer Python** (chọn) | Ngắn, dễ đọc, xử lý sửa và xóa rõ ràng | Phải tự bảo trì, chạy một tiến trình |
| Doris Kafka Connector | Không cần viết mã, chạy trong Kafka Connect | Thêm một plugin phải ghim và kiểm tra. Che mất logic mà lab muốn minh họa |
| Doris Routine Load | Có sẵn trong Doris | Định dạng before/after của Debezium phải ánh xạ lại, nhất là lệnh xóa |

## Lí do chọn

- Kafka là nền tảng chuẩn của Debezium, gặp lỗi dễ tra cứu.
- KRaft giúp chỉ cần một container.
- [consumer.py](../../../dwh/consumer.py) cho thấy một sự kiện thay đổi trở thành lệnh upsert hay xóa thế nào. Đó là mục đích của luồng này.

## Đánh đổi

- Kafka 3.9 đã hết hỗ trợ từ ngày 3/7/2026.
- Một broker thì không có dự phòng, và Kafka trong lab chưa có TLS hay xác thực.

## Khi nào xem lại

Ngay bây giờ: nâng lên bản 4.x còn hỗ trợ rồi chạy lại `make kafka` và `make cdc-test`. Nếu thêm nhiều bảng, chuyển sang connector của Doris.

Nguồn: [vòng đời Kafka](https://endoflife.date/apache-kafka), [repo Redpanda](https://github.com/redpanda-data/redpanda), [kiến trúc Pulsar](https://pulsar.apache.org/docs/next/concepts-architecture-overview/)
