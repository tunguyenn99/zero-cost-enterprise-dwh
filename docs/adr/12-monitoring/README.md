# 12. Monitoring

[Tiếng Việt](#12-giám-sát)

**Status:** Accepted · **Tools:** Prometheus 3.17, Grafana 13.0

## Context

CDC can fail quietly: every container is up, yet orders stop arriving. The lab must show whether the layers still match the source.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Prometheus** (chosen, metrics) | Doris publishes metrics in its format, and Kafka has a ready exporter. Alert rules are files in Git | Not meant for long retention | Apache 2.0 |
| **Grafana** (chosen, display) | Dashboards and data sources load from files. Reads many sources | One more service beside Superset | AGPL 3.0 |
| VictoriaMetrics | Works like Prometheus with less storage and longer retention | The benefits appear at a larger scale | Apache 2.0 |
| Zabbix | Complete server monitoring with built-in alerts | Focused on hosts, needs a database | AGPL 3.0 |
| Datadog | Nothing to operate | Paid, and sends data outside the machine | Proprietary |
| dbt tests only | Already present | Run only when dbt runs, and cannot see CDC lag | None |

## Why these

- The most useful numbers here are about data, not CPU. [metrics.py](../../../dwh/metrics.py) publishes row counts and revenue per layer, and Prometheus collects them with everything else.
- Alert rules and dashboards are files, so changes are reviewed like code.
- Superset stays for business questions, Grafana for "is the pipeline healthy?".

## Costs

- Alerts are only visible on screen. Nothing sends email or chat messages yet.
- Both versions have short support: Grafana 13.0 until 9 January 2027, Prometheus 3.17 until 22 January 2027.

## Revisit when

January 2027, for the version upgrade. Prometheus 3.13 has support until July 2027, so it needs fewer upgrades. Add Alertmanager when someone must be notified.

Sources: [Grafana lifecycle](https://endoflife.date/grafana), [Prometheus lifecycle](https://endoflife.date/prometheus), [VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics)

# 12. Giám sát

**Trạng thái:** Đã chọn · **Công cụ:** Prometheus 3.17, Grafana 13.0

## Bối cảnh

CDC có thể hỏng mà không báo gì: mọi container vẫn chạy nhưng đơn hàng không tới nữa. Lab phải cho thấy các tầng có còn khớp với nguồn không.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **Prometheus** (chọn, số liệu) | Doris xuất số liệu đúng định dạng này, Kafka có sẵn exporter. Luật cảnh báo là file trong Git | Không dành cho lưu trữ dài hạn | Apache 2.0 |
| **Grafana** (chọn, hiển thị) | Nạp dashboard và nguồn dữ liệu từ file, đọc được nhiều nguồn | Thêm một dịch vụ bên cạnh Superset | AGPL 3.0 |
| VictoriaMetrics | Dùng như Prometheus, tốn ít đĩa hơn và lưu được lâu hơn | Lợi ích chỉ rõ ở quy mô lớn | Apache 2.0 |
| Zabbix | Giám sát máy chủ đầy đủ, có sẵn cảnh báo | Tập trung vào máy chủ, cần database | AGPL 3.0 |
| Datadog | Không phải vận hành | Trả phí và gửi dữ liệu ra ngoài máy | Độc quyền |
| Chỉ dùng kiểm thử dbt | Đã có sẵn | Chỉ chạy khi dbt chạy, không thấy độ trễ CDC | Không có |

## Lí do chọn

- Số liệu hữu ích nhất ở đây là về dữ liệu, không phải CPU. [metrics.py](../../../dwh/metrics.py) xuất số dòng và doanh thu của từng tầng, Prometheus thu cùng với các số liệu khác.
- Luật cảnh báo và dashboard đều là file, nên thay đổi được review như mã nguồn.
- Superset trả lời câu hỏi kinh doanh, Grafana trả lời "pipeline có khỏe không?".

## Đánh đổi

- Cảnh báo chỉ hiện trên màn hình, chưa gửi email hay tin nhắn.
- Cả hai phiên bản sắp hết hỗ trợ: Grafana 13.0 ngày 9/1/2027, Prometheus 3.17 ngày 22/1/2027.

## Khi nào xem lại

Tháng 1/2027, để nâng phiên bản. Prometheus 3.13 được hỗ trợ tới tháng 7/2027 nên ít phải nâng hơn. Thêm Alertmanager khi cần báo cho người trực.

Nguồn: [vòng đời Grafana](https://endoflife.date/grafana), [vòng đời Prometheus](https://endoflife.date/prometheus), [VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics)
