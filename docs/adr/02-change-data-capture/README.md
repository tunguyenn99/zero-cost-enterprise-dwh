# 02. Change data capture

[Tiếng Việt](#02-bắt-thay-đổi-dữ-liệu-cdc)

**Status:** Accepted, two paths kept on purpose · **Tools:** Flink CDC, Debezium

## Context

New, changed and deleted orders must reach Doris without rescanning the whole table. Only one path runs at a time.

## Comparison

| Option | How it works | Strengths | Weaknesses for this lab |
|---|---|---|---|
| **Flink CDC** (path A) | Reads the database log and writes to Doris in one Flink job | Fewest moving parts. The whole pipeline is [one SQL file](../../../flink/orders.sql) | One reader per job. No replay log for other consumers |
| **Debezium on Kafka Connect** (path B) | Publishes each change as a Kafka event | Several consumers can read and replay the same events | Needs Kafka, Kafka Connect and a consumer |
| Debezium Server | Debezium without Kafka Connect, sends to other messaging systems | Lighter than path B | Still needs a target system and code to load Doris |
| Airbyte | Connector platform with a web UI. Its PostgreSQL CDC uses Debezium inside | Hundreds of connectors | Syncs on a schedule, runs a full platform, and uses Elastic License 2.0 |
| Polling by `updated_at` | A query on a timer | No extra tools | Misses deletes and changes between two polls |

## Why these

- Path A is the default suggestion: least memory and least code for one table and one target.
- Path B shows when a shared event log is worth its price: more than one consumer, or a need to replay.
- Both use the same PostgreSQL plugin (`pgoutput`) and pass the same `make cdc-test`, so they can be compared fairly.

## Costs

- Two paths mean two replication slots to watch. Running both at once writes the same rows twice.
- Flink checkpoints are not kept across restarts in this lab.

## Revisit when

A second system needs order events (keep only path B), or the project has to be simplified (keep only path A).

Sources: [Flink CDC](https://nightlies.apache.org/flink/flink-cdc-docs-stable/), [Debezium Server](https://debezium.io/documentation/reference/stable/operations/debezium-server.html), [Airbyte licence](https://github.com/airbytehq/airbyte/blob/master/LICENSE)

# 02. Bắt thay đổi dữ liệu (CDC)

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
