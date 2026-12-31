# 02. Bắt thay đổi dữ liệu (CDC)

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, chủ ý giữ hai luồng · **Công cụ:** Flink CDC, Debezium

![Đã chọn: Flink CDC, Debezium. So sánh với: Airbyte](../images/02-tools.vi.png)

## Kiến thức nền

**Ingestion (thu nạp dữ liệu)** là việc đưa dữ liệu từ hệ thống nguồn vào kho phân tích. Hãy hình dung như chở hàng từ nhiều cửa hàng về kho trung tâm. Có hai cách chở:

| Cách | Hoạt động | Hợp khi | Trong lab |
|---|---|---|---|
| **Batch** (theo lô) | Cứ một khoảng thời gian chở một chuyến lớn | Dữ liệu ít đổi, trễ một giờ vẫn ổn | Sản phẩm, mỗi giờ một lần |
| **Streaming** (theo luồng) | Có gì mới là chở ngay | Cần số liệu gần như tức thì | Đơn hàng |

![Batch gom thay đổi rồi chuyển theo lịch, streaming chuyển từng thay đổi ngay](../images/02-batch-streaming.vi.svg)

**CDC (Change Data Capture, bắt thay đổi dữ liệu)** là một cách làm streaming: chỉ lấy *những gì vừa thay đổi*, thay vì chép lại cả bảng. Giống như thay vì photo lại cả cuốn sổ mỗi ngày, bạn chỉ chép những dòng vừa được thêm, sửa hoặc xóa.

CDC biết có thay đổi nhờ đọc nhật ký của database. PostgreSQL luôn ghi mọi thay đổi vào nhật ký **WAL** để phục hồi khi gặp sự cố. CDC đọc chính nhật ký đó, nên không phải truy vấn liên tục vào bảng và thấy được cả lệnh xóa.

Hành trình của đơn 1001:

![Mỗi dòng nhật ký thành một sự kiện CDC và thay đổi một dòng trong kho](../images/02-cdc.vi.svg)

Mỗi sự kiện của Debezium có phần `before` (trước khi đổi) và `after` (sau khi đổi). Bên nhận dựa vào đó để thêm, sửa hoặc xóa dòng 1001 trong kho.

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Snapshot | Bản chép toàn bộ bảng tại một thời điểm, thường làm một lần đầu tiên trước khi CDC chạy tiếp |
| Publication | Danh sách bảng mà PostgreSQL cho phép phát thay đổi ra ngoài |
| Replication slot | Cái đánh dấu trang: PostgreSQL nhớ bên đọc đã đọc tới đâu và giữ lại phần chưa đọc |
| Upsert | Có rồi thì cập nhật, chưa có thì thêm mới |
| Độ trễ (lag) | Khoảng cách giữa lúc nguồn đổi và lúc kho nhận được |

**Thử ngay:** sau `make demo`, chạy `make flink`, chờ một chút rồi chạy `make cdc-test`. Bài kiểm thử tạo một đơn, đổi trạng thái, xóa đơn, và kiểm tra Doris nhận đủ cả ba bước.

### Trong lab

![Luồng A: job Flink đưa đơn hàng liên tục vào Doris](../../screenshots/flink.png)

*Luồng A: job Flink đưa đơn hàng liên tục vào Doris.*

![Luồng B: connector Debezium trong Kafka UI](../../screenshots/debezium.png)

*Luồng B: connector Debezium trong Kafka UI.*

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
