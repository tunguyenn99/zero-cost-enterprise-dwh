# 05. Điều phối

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn, cần nâng phiên bản lớn · **Công cụ:** Apache Airflow 2.10

![Đã chọn: Airflow. So sánh với: Dagster, Prefect, Kestra](../images/05-tools.vi.png)

## Kiến thức nền

**Điều phối (orchestration)** là việc quyết định chạy cái gì, khi nào, theo thứ tự nào, và làm gì khi lỗi. Nhạc công chơi nhạc, còn nhạc trưởng ra hiệu khi nào chơi. Airflow là nhạc trưởng: nó không tự xử lý dữ liệu mà gọi Spark và dbt làm.

<img src="../images/photo-orchestra.jpg" width="480" alt="Nhạc trưởng không chơi nhạc cụ nào nhưng ra hiệu cho mọi người khi nào bắt đầu. Airflow làm việc đó với Spark và dbt.">

*Nhạc trưởng không chơi nhạc cụ nào nhưng ra hiệu cho mọi người khi nào bắt đầu. Airflow làm việc đó với Spark và dbt. Ảnh: [Peter Curbishley](https://www.flickr.com/photos/80942291@N00/44882276352), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), đã thu nhỏ.*

Vì sao không đặt giờ là xong? Giả sử chép sản phẩm lúc 1:00 và làm báo cáo lúc 1:10. Hôm nào bước chép mất 15 phút, báo cáo sẽ chạy trên dữ liệu cũ mà không ai hay. Công cụ điều phối cho phép nói: "chỉ làm báo cáo *sau khi* chép xong".

![Đặt giờ cố định thì bước chép chậm khiến báo cáo dùng dữ liệu cũ. Có điều phối thì báo cáo chờ](../images/05-schedule.vi.svg)

```
products_hourly  --chép xong-->  dbt_build  -->  Gold đã cập nhật
     (lỗi thì thử lại 2 lần)
```

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| DAG | Sơ đồ các bước, có hướng và không quay vòng. Mỗi quy trình trong Airflow là một DAG |
| Task | Một bước trong DAG |
| Schedule | Lịch chạy, ví dụ mỗi giờ |
| Retry | Tự chạy lại khi lỗi |
| Dataset | Dấu hiệu "dữ liệu này vừa được cập nhật", dùng để kích hoạt DAG khác |
| Backfill | Chạy bù cho những ngày đã qua |

**Thử ngay:** trong Airflow, bật `dbt_build`, rồi chạy tay `products_hourly`. Khi nó xong, `dbt_build` tự chạy dù bạn không bấm gì.

### Trong lab

![Danh sách DAG trong Airflow](../../screenshots/airflow.png)

*Danh sách DAG trong Airflow.*

## Bối cảnh

Cần một công cụ khởi động job Spark, thử lại khi lỗi và chỉ chạy dbt sau khi có sản phẩm mới.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **Airflow** (chọn) | Được biết tới nhiều nhất. Dataset cho phép DAG này kích hoạt DAG kia | Nặng so với ba DAG. Nâng phiên bản lớn phải đổi API | Apache 2.0 |
| Dagster | Xoay quanh tài sản dữ liệu, tích hợp dbt tốt, dễ kiểm thử trên máy | Phải học khái niệm mới, ít đội dùng hơn | Apache 2.0 |
| Prefect | Viết bằng hàm Python thường, bắt đầu nhẹ | Lineage của tài sản dữ liệu không phải trọng tâm | Apache 2.0 |
| Kestra | Workflow bằng YAML, nhiều plugin, giao diện tốt | Máy chủ JVM, logic nằm ngoài Python | Apache 2.0 |
| cron | Có sẵn trên mọi máy Linux | Không có lịch sử, thử lại hay phụ thuộc giữa các job | Có sẵn trong hệ thống |

## Lí do chọn Airflow

- Project mô phỏng nền tảng doanh nghiệp, và Airflow là công cụ người đọc dễ gặp nhất khi đi làm.
- `products_hourly` phát ra một Dataset và `dbt_build` chạy theo đó, không phải đoán giờ.
- Chế độ standalone chỉ cần một container.

## Đánh đổi

- Airflow 2 đã hết vòng đời từ ngày 22/4/2026 và không còn bản vá bảo mật. Lab chỉ mở cổng trên 127.0.0.1.
- dbt phải nằm trong môi trường Python riêng vì thư viện xung đột với Airflow.
- Chế độ standalone với SQLite không phù hợp cho production.

## Khi nào xem lại

Ngay bây giờ: lên kế hoạch chuyển sang Airflow 3. Phần import và Dataset (bản 3 gọi là Asset) trong [dags/](../../../dags/README.vi.md) phải sửa. Nếu đằng nào cũng viết lại DAG, nên so với Dagster trước, vì phần lớn công việc ở đây là mô hình dbt.

Nguồn: [các phiên bản Airflow được hỗ trợ](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html), [vòng đời Airflow](https://endoflife.date/apache-airflow)
