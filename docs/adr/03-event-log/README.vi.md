# 03. Log sự kiện và consumer

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, cần nâng phiên bản · **Công cụ:** Apache Kafka 3.9, consumer Python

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
