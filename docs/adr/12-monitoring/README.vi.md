# 12. Giám sát

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Prometheus 3.17, Grafana 13.0

![Đã chọn: Prometheus, Grafana. So sánh với: VictoriaMetrics, Zabbix, Datadog](../images/12-tools.vi.png)

## Kiến thức nền

**Giám sát (monitoring)** là đo liên tục để biết hệ thống có khỏe không, giống bảng đồng hồ trên xe: bạn biết sắp hết xăng trước khi xe dừng.

<img src="../images/photo-fuel-gauge.jpg" width="480" alt="Đèn báo sáng lên trước khi xe dừng. Một cảnh báo tốt cũng vậy.">

*Đèn báo sáng lên trước khi xe dừng. Một cảnh báo tốt cũng vậy. Ảnh: [chrismetcalfTV](https://www.flickr.com/photos/73207064@N00/185202451), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), đã thu nhỏ.*

Với dữ liệu, có hai loại sức khỏe cần đo:

| Loại | Câu hỏi | Ví dụ trong lab |
|---|---|---|
| Hệ thống | Dịch vụ có chạy không, có quá tải không? | Doris có trả lời không |
| Dữ liệu | Dữ liệu có đủ, đúng, kịp thời không? | Số đơn ở Bronze có bằng ở nguồn không |

Loại thứ hai hay bị quên. Một đường ống có thể "xanh" hết mà số liệu vẫn sai.

Cách hai công cụ phối hợp:

```
metrics.py đưa ra con số  <-- Prometheus đến lấy mỗi 30 giây và lưu lại
                                  |-- kiểm tra luật cảnh báo
                                  `-- Grafana hỏi số liệu và vẽ biểu đồ
```

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Metric | Con số đo theo thời gian, ví dụ `shop_orders` |
| Label | Nhãn phân biệt, ví dụ `layer="bronze"` hay `layer="source"` |
| Scrape | Mỗi lần Prometheus đến lấy số liệu |
| Exporter | Chương trình nhỏ đổi số liệu của dịch vụ khác sang dạng Prometheus đọc được |
| Alert rule | Điều kiện để báo động, ví dụ "lệch quá 100 đơn trong 10 phút" |
| Đối chiếu (reconciliation) | So hai nơi để chắc chắn số khớp nhau |

Luật cảnh báo có thời gian chờ (10 phút ở ví dụ trên) vì CDC luôn trễ một chút. Báo động ngay khi lệch một đơn sẽ kêu liên tục và mọi người sẽ bỏ qua nó.

**Thử ngay:** chạy `make monitoring`, mở Grafana ở http://localhost:13000. Chạy `make stop-cdc`, chờ vài phút và xem Bronze tụt dần so với nguồn.

### Trong lab

![Dashboard vận hành trong Grafana](../../screenshots/grafana.png)

*Dashboard vận hành trong Grafana.*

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
