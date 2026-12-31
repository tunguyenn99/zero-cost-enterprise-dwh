# 06. Analytical warehouse

[Tiếng Việt](#06-kho-dữ-liệu-phân-tích)

**Status:** Accepted · **Tools:** Apache Doris 4.1

## Context

The warehouse receives a stream of inserts, updates and deletes, and serves dashboards at the same time. BI tools and dbt must connect easily.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Doris** (chosen) | Unique Key tables apply updates at write time. Works with MySQL clients. The project ships its own dbt adapter | Smaller community than ClickHouse. Frontend and backend processes use a lot of memory | Apache 2.0 |
| ClickHouse | Very fast scans, large community, also offers a MySQL interface | `ReplacingMergeTree` removes duplicates in the background at an unknown time, so exact counts need `FINAL` or similar | Apache 2.0 |
| StarRocks | Shares its origin with Doris. Primary Key tables update in real time | Equally heavy. No clear gain over Doris here | Apache 2.0 |
| DuckDB | No server, tiny footprint, excellent on one machine | Runs inside one process, so a stream writer and BI readers cannot easily share it | MIT |
| PostgreSQL | One database fewer to learn | Row storage slows large aggregations | PostgreSQL |
| BigQuery, Snowflake | No servers to run | Paid cloud services, against the zero-cost local goal | Proprietary |

## Why Doris

- Orders change status often. With merge-on-write, a query sees the latest version of each order without special syntax, so revenue matches the source.
- One MySQL-compatible port serves PyMySQL, Spark, Superset and Power BI.
- Separate accounts per role and per layer are plain SQL grants.

## Costs

- Doris is one of the largest memory users in the lab: 2.6 GB when measured on 31 December 2026. On an 8 GB machine, start the other services in groups.
- One replica and one bucket per table: fine for a lab, not a performance test. This record makes no speed claim, because no benchmark was run.

## Revisit when

Only one person uses the data and streaming is dropped (DuckDB would be much simpler), or data is mostly append-only events (test ClickHouse).

Sources: [Doris updates](https://doris.apache.org/docs/4.x/data-operate/update/update-overview/), [Doris MySQL protocol](https://doris.apache.org/docs/4.x/connection-integration/mysql-proto/), [ClickHouse ReplacingMergeTree](https://clickhouse.com/docs/engines/table-engines/mergetree-family/replacingmergetree), [ClickHouse MySQL interface](https://clickhouse.com/docs/interfaces/mysql), [StarRocks introduction](https://docs.starrocks.io/docs/introduction/StarRocks_intro/)

# 06. Kho dữ liệu phân tích

**Trạng thái:** Đã chọn · **Công cụ:** Apache Doris 4.1

## Bối cảnh

Kho nhận liên tục lệnh thêm, sửa, xóa và cùng lúc phục vụ dashboard. Công cụ BI và dbt phải kết nối dễ dàng.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **Doris** (chọn) | Bảng Unique Key áp dụng cập nhật ngay khi ghi. Dùng được với client MySQL. Dự án tự phát hành adapter dbt | Cộng đồng nhỏ hơn ClickHouse. Tiến trình frontend và backend tốn nhiều bộ nhớ | Apache 2.0 |
| ClickHouse | Quét dữ liệu rất nhanh, cộng đồng lớn, cũng có giao diện MySQL | `ReplacingMergeTree` loại dòng trùng ở nền, không biết trước lúc nào, nên muốn đếm đúng phải dùng `FINAL` hoặc cách tương tự | Apache 2.0 |
| StarRocks | Cùng gốc với Doris. Bảng Primary Key cập nhật theo thời gian thực | Nặng tương đương, không có lợi ích rõ so với Doris ở đây | Apache 2.0 |
| DuckDB | Không cần máy chủ, rất nhẹ, xuất sắc trên một máy | Chạy trong một tiến trình, nên luồng ghi và công cụ BI khó dùng chung | MIT |
| PostgreSQL | Bớt một database phải học | Lưu theo dòng nên tổng hợp dữ liệu lớn chậm | PostgreSQL |
| BigQuery, Snowflake | Không phải vận hành máy chủ | Dịch vụ đám mây trả phí, trái mục tiêu miễn phí và chạy cục bộ | Độc quyền |

## Lí do chọn Doris

- Đơn hàng đổi trạng thái thường xuyên. Với merge-on-write, câu truy vấn luôn thấy bản mới nhất của mỗi đơn mà không cần cú pháp riêng, nên doanh thu khớp với nguồn.
- Một cổng tương thích MySQL phục vụ được PyMySQL, Spark, Superset và Power BI.
- Tách tài khoản theo vai trò và theo tầng chỉ bằng lệnh GRANT.

## Đánh đổi

- Doris là một trong những dịch vụ tốn bộ nhớ nhất lab: 2,6 GB khi đo ngày 31/12/2026. Máy 8 GB phải bật các dịch vụ khác theo nhóm.
- Mỗi bảng một bản sao và một bucket: đủ cho lab, không phải phép đo hiệu năng. ADR này không khẳng định gì về tốc độ vì chưa chạy benchmark.

## Khi nào xem lại

Khi chỉ một người dùng dữ liệu và bỏ streaming (DuckDB đơn giản hơn nhiều), hoặc khi dữ liệu chủ yếu là sự kiện chỉ ghi thêm (nên thử ClickHouse).

Nguồn: [cập nhật dữ liệu trong Doris](https://doris.apache.org/docs/4.x/data-operate/update/update-overview/), [giao thức MySQL của Doris](https://doris.apache.org/docs/4.x/connection-integration/mysql-proto/), [ClickHouse ReplacingMergeTree](https://clickhouse.com/docs/engines/table-engines/mergetree-family/replacingmergetree), [giao diện MySQL của ClickHouse](https://clickhouse.com/docs/interfaces/mysql), [giới thiệu StarRocks](https://docs.starrocks.io/docs/introduction/StarRocks_intro/)
