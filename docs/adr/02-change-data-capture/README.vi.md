# 02. Bắt thay đổi dữ liệu (CDC)

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, chủ ý giữ hai luồng · **Công cụ:** Flink CDC, Debezium

## Bối cảnh

Đơn mới, đơn sửa và đơn xóa phải tới Doris mà không quét lại cả bảng. Mỗi thời điểm chỉ chạy một luồng.

## So sánh

| Lựa chọn | Cách hoạt động | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|---|
| **Flink CDC** (luồng A) | Đọc log của database và ghi vào Doris trong cùng một job Flink | Ít thành phần nhất. Cả luồng nằm trong [một file SQL](../../../flink/orders.sql) | Mỗi job một bên đọc, không có log để hệ thống khác đọc lại |
| **Debezium trên Kafka Connect** (luồng B) | Đưa mỗi thay đổi thành một sự kiện Kafka | Nhiều bên cùng đọc và đọc lại được | Cần Kafka, Kafka Connect và một consumer |
| Debezium Server | Debezium không cần Kafka Connect, gửi sang hệ thống khác | Nhẹ hơn luồng B | Vẫn cần hệ thống đích và mã để nạp vào Doris |
| Airbyte | Nền tảng connector có giao diện web. CDC PostgreSQL bên trong dùng Debezium | Hàng trăm connector | Đồng bộ theo lịch, phải chạy cả nền tảng, giấy phép Elastic License 2.0 |
| Truy vấn định kỳ theo `updated_at` | Một câu query chạy theo giờ | Không cần thêm công cụ | Bỏ sót đơn bị xóa và thay đổi xảy ra giữa hai lần đọc |

## Lí do chọn

- Luồng A nên dùng trước: ít bộ nhớ và ít mã nhất khi chỉ có một bảng và một đích.
- Luồng B cho thấy khi nào một log sự kiện dùng chung đáng giá: có nhiều bên đọc, hoặc cần đọc lại.
- Cả hai dùng chung plugin `pgoutput` của PostgreSQL và cùng phải qua `make cdc-test`, nên so sánh được công bằng.

## Đánh đổi

- Hai luồng là hai replication slot phải theo dõi. Chạy cùng lúc sẽ ghi trùng các dòng.
- Checkpoint của Flink trong lab không được giữ lại khi khởi động lại.

## Khi nào xem lại

Khi hệ thống thứ hai cần sự kiện đơn hàng (chỉ giữ luồng B), hoặc khi cần đơn giản hóa project (chỉ giữ luồng A).

Nguồn: [Flink CDC](https://nightlies.apache.org/flink/flink-cdc-docs-stable/), [Debezium Server](https://debezium.io/documentation/reference/stable/operations/debezium-server.html), [giấy phép Airbyte](https://github.com/airbytehq/airbyte/blob/master/LICENSE)
