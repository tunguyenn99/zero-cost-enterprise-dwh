# 05. Orchestration

[Tiếng Việt](#05-điều-phối)

**Status:** Accepted, major upgrade needed · **Tools:** Apache Airflow 2.10

## Context

Something must start the Spark jobs, retry failures and run dbt only after new products arrive.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Airflow** (chosen) | The most widely known option. Datasets start one DAG after another | Heavy for three DAGs. The major upgrade changes APIs | Apache 2.0 |
| Dagster | Built around data assets, strong dbt integration and local testing | New concepts to learn. Fewer teams run it | Apache 2.0 |
| Prefect | Ordinary Python functions, light to start | Asset lineage is less central | Apache 2.0 |
| Kestra | Workflows in YAML, many plugins, good UI | JVM server. Logic lives outside Python | Apache 2.0 |
| cron | Already on every Linux machine | No history, retries or dependencies between jobs | Part of the system |

## Why Airflow

- The project imitates an enterprise platform, and Airflow is what a reader is most likely to meet at work.
- `products_hourly` publishes a Dataset, and `dbt_build` starts from it. No guessing with fixed times.
- Standalone mode needs only one container.

## Costs

- Airflow 2 reached end of life on 22 April 2026. It gets no more security fixes. The lab binds it to 127.0.0.1 only.
- dbt lives in its own Python environment because its dependencies conflict with Airflow's.
- Standalone mode with SQLite is not suitable for production.

## Revisit when

Now: plan the move to Airflow 3. Imports and Datasets (called Assets in version 3) need changes in [dags/](../../../dags/README.md). If the DAGs are rewritten anyway, compare with Dagster first, because most of the work here is dbt models.

Sources: [Airflow supported versions](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html), [Airflow lifecycle](https://endoflife.date/apache-airflow)

# 05. Điều phối

**Trạng thái:** Đã chọn, cần nâng phiên bản lớn · **Công cụ:** Apache Airflow 2.10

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

Ngay bây giờ: lên kế hoạch chuyển sang Airflow 3. Phần import và Dataset (bản 3 gọi là Asset) trong [dags/](../../../dags/README.md) phải sửa. Nếu đằng nào cũng viết lại DAG, nên so với Dagster trước, vì phần lớn công việc ở đây là mô hình dbt.

Nguồn: [các phiên bản Airflow được hỗ trợ](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html), [vòng đời Airflow](https://endoflife.date/apache-airflow)
