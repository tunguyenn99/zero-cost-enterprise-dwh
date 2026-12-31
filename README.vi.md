# Kho dữ liệu bán lẻ chạy cục bộ

[English](README.md) · **Tiếng Việt**

Lab tạo giao dịch thương mại điện tử bằng Faker, đồng bộ về Apache Doris, biến đổi bằng dbt và hiển thị trên Superset. Dữ liệu mẫu gồm 2.000 khách hàng, 100 sản phẩm và 15.000 đơn trong 180 ngày. Đây là dữ liệu mô phỏng, có tăng trưởng, cao điểm cuối tuần, ngày sale 9/9 tới 12/12, sản phẩm bán chạy và khách quay lại.

![Kiến trúc: Faker, PostgreSQL và MySQL, thu nạp qua Flink, Kafka hoặc Spark, Apache Doris với dbt, rồi Superset và Power BI](docs/architecture/architecture.vi.gif)

Nét liền là dữ liệu, nét đứt là Airflow điều phối, nét chấm là giám sát, metadata và công cụ xem. [Bản SVG](docs/architecture/architecture.vi.svg) · [Ảnh các giao diện](docs/screenshots/README.vi.md) · [Bảo mật và vận hành](SECURITY.md)

## Các công cụ và vai trò

| Công cụ | Dùng để làm gì | Vai trò trong lab |
|---|---|---|
| Faker | Sinh dữ liệu giả | Tạo khách, sản phẩm, đơn hàng và thay đổi liên tục |
| PostgreSQL | Cơ sở dữ liệu giao dịch | Nguồn đơn hàng và khách hàng, phát thay đổi qua WAL |
| MySQL | Cơ sở dữ liệu giao dịch | Nguồn sản phẩm và tồn kho, đóng vai hệ thống ERP |
| Flink CDC | Xử lý luồng | Luồng A: đọc thay đổi từ PostgreSQL và ghi thẳng vào Doris |
| Debezium | Bắt thay đổi dữ liệu | Luồng B: chuyển thay đổi của PostgreSQL thành sự kiện Kafka |
| Kafka | Hàng đợi sự kiện | Luồng B: giữ sự kiện để consumer đọc lại được khi lỗi |
| Spark | Xử lý theo lô | Chép sản phẩm từ MySQL, lưu trữ đơn cũ sang Iceberg |
| Airflow | Lập lịch | Chạy và thử lại các job Spark, sau đó tạo lại và kiểm thử mô hình dbt |
| Apache Doris | Kho dữ liệu phân tích | Chứa ba tầng Bronze, Silver, Gold |
| dbt | Biến đổi bằng SQL | Tạo mô hình Silver, Gold, kiểm thử và tài liệu lineage |
| Iceberg | Định dạng bảng | Bảng lưu trữ lạnh có snapshot trên file Parquet |
| MinIO | Lưu trữ object kiểu S3 | Chứa file của Iceberg |
| Nessie | Catalog có phiên bản | Ghi lại bảng Iceberg nào hợp lệ, theo commit như Git |
| Superset | BI trên web | Dashboard bán hàng 3 tab |
| Power BI | BI trên máy tính | Đọc Gold qua Power Query |
| Prometheus | Thu số liệu và luật cảnh báo | Lấy số dòng, doanh thu, độ trễ replication và Kafka mỗi 30 giây |
| Grafana | Dashboard giám sát | Cho biết CDC có theo kịp không và các tầng có khớp nhau không |
| OpenMetadata | Danh mục dữ liệu | Giải thích từng bảng và hiển thị lineage từ Bronze tới Gold |
| Adminer, Kafka UI | Giao diện quản trị | Xem dữ liệu nguồn, topic và connector |
| Docker Compose, uv | Vận hành | Chạy dịch vụ, khóa phiên bản Python |
| GitHub Actions | CI/CD | Kiểm tra mỗi lần push, sau đó deploy metadata lên OpenMetadata từ `main` |

Bạn mới học data engineering? Kiến thức nền của từng khái niệm, lí do chọn công cụ và so sánh với công cụ tương đương nằm trong [hồ sơ quyết định kiến trúc](docs/adr/README.vi.md).

## Mô hình dữ liệu và báo cáo

| Tầng | Mô hình | Trả lời câu hỏi |
|---|---|---|
| Silver | `customers`, `products`, `order_details` | Dữ liệu sạch: tên thành phố thống nhất, khoảng giá, trạng thái chuẩn |
| Gold | `daily_sales` | Doanh thu mỗi ngày theo ngành hàng (nguồn cho Power BI) |
| Gold | `sales_by_day` | Bán được bao nhiêu, hủy bao nhiêu, ở đâu, vào thứ mấy? |
| Gold | `monthly_category` | Ngành hàng nào đang tăng hay giảm so với tháng trước? |
| Gold | `product_performance` | Sản phẩm nào tạo ra 80% doanh thu, và cái nào sắp hết hàng? |
| Gold | `customer_segments` | Ai là khách tốt nhất, ai sắp rời bỏ (RFM)? |
| Gold | `cohort_retention` | Khách mua lần đầu quay lại bao nhiêu phần trăm sau mỗi tháng? |

![Tab Tổng quan của dashboard Superset](docs/screenshots/superset-overview.png)

Hai tab còn lại: [Sản phẩm](docs/screenshots/superset-products.png) và [Khách hàng](docs/screenshots/superset-customers.png). Chi tiết ở [dbt/](dbt/README.vi.md) và [bi/](bi/README.vi.md).

## Chạy lần đầu

Dùng Linux x86-64, Docker Compose v2.24+, Python 3.12, uv, GNU Make và curl. Lần đầu cần Internet để tải image, thư viện và JAR. Máy 8 GB nên chạy từng nhóm dịch vụ. Các lệnh bên dưới chạy từ thư mục gốc.

```sh
make demo
make permissions
make check
make status
```

`make demo` tạo `.env` và khóa cục bộ, khởi động nguồn và Faker, tạo kho, nạp snapshot ba bảng rồi chạy dbt. Lệnh này **thay dữ liệu Bronze** khi chạy lại. Nó kiểm tra các bảng tạm trước khi thay từng bảng. Việc thay ba bảng không phải một giao dịch chung. Dừng CDC và Airflow trước khi nạp lại. Nếu chỉ muốn xem dữ liệu hiện tại, dùng `make check`.

`make check` đối chiếu số đơn và doanh thu của Gold với Bronze. Bảng khách hàng chỉ được nạp qua snapshot, không đi qua CDC, và không kèm họ tên.

Nếu bạn đã chạy bản cũ với 200 khách, Faker sẽ bổ sung khách và lịch sử đơn ở lần khởi động tới. Chạy lại `make demo` để nạp chúng vào kho.

## Cấu hình

| Nơi lưu | Nội dung | Cách tạo |
|---|---|---|
| `.env` | Cổng trên máy và image MinIO, không có mật khẩu | `make env` sao chép từ [.env.example](.env.example) |
| `.local/secrets/` | Mật khẩu và khóa, mỗi tài khoản một file | `make secrets` tạo ngẫu nhiên |

Cả hai đều bị Git bỏ qua. Sửa `.env` khi trùng cổng, rồi chạy lại lệnh `make` của dịch vụ đó. Mật khẩu không đặt trong `.env` vì biến môi trường hiện ra khi chạy `docker inspect`. Compose mount từng file vào `/run/secrets` của đúng service cần dùng.

## Chạy từng luồng

Sau demo, chọn một luồng CDC tại một thời điểm. Flink chạy SQL Client local chung network namespace với Doris do backend quảng bá địa chỉ loopback.

```sh
make flink
make cdc-test
make stop-cdc

make kafka
make cdc-test
make stop-cdc
```

Chờ connector khởi động trước khi kiểm thử. Test tạo một đơn có ID âm, chờ Doris nhận trạng thái paid, đổi thành cancelled rồi xóa và kiểm tra. Mỗi connector giữ một replication slot riêng. Nếu bỏ lỡ sự kiện xóa trong lúc chuyển luồng, dừng các luồng rồi nạp lại snapshot.

| Lệnh | Chức năng |
|---|---|
| `make sources` | Bật PostgreSQL, MySQL và Faker |
| `make warehouse` | Khởi tạo schema, bảng và phân quyền Doris |
| `make models` | Chạy dbt build |
| `make docs` | Tạo dbt Docs trong dbt/target |
| `make cold` | Bật MinIO, tạo bucket archive, cấp quyền cho Spark và bật Nessie |
| `make batch` | Kiểm tra checksum JAR, chạy Airflow và Spark local |
| `make bi` | Bật Superset và cấu hình kết nối chỉ đọc |
| `make dashboard` | Tạo hoặc cập nhật dashboard Phân tích bán hàng. Chỉnh sửa tay trên dashboard này sẽ bị ghi đè |
| `make monitoring` | Bật Prometheus và Grafana |
| `make openmetadata` | Bật OpenMetadata. Cần khoảng 2,5 GB bộ nhớ |
| `make metadata` | Deploy cấu trúc bảng, mô tả và lineage lên OpenMetadata |
| `make adminer` | Bật giao diện quản lý hai nguồn |
| `make stop` | Dừng riêng lab, giữ volume |

DAG products_hourly đọc MySQL qua JDBC mỗi giờ, upsert sản phẩm vào Bronze. DAG dbt_build chạy sau mỗi lần nạp thành công. Bật cold storage trước khi trigger archive_orders trong Airflow. DAG này ghi thay thế bảng lake.shop.orders bằng các đơn trên 90 ngày và đọc lại để kiểm tra số dòng. Bản thử giữ dữ liệu nóng, chưa dọn snapshot cũ. Tính tới 31/12/2026, Docker Hub không còn cung cấp image MinIO mặc định, nên máy mới phải khai báo MINIO_IMAGE và MC_IMAGE trong `.env` bằng image tương thích mà bạn có quyền sử dụng. Xem [ADR 09](docs/adr/09-object-storage/README.vi.md).

## Kết nối

Bảng dưới dùng cổng mặc định trong `.env.example`. Mật khẩu nằm trong từng file thuộc `.local/secrets/`. Chỉ xem trên máy cá nhân. PostgreSQL và MySQL trong Adminer dùng tên host nội bộ pg và mysql.

| Dịch vụ | Địa chỉ trên máy | Tài khoản và file mật khẩu |
|---|---|---|
| PostgreSQL shop | 127.0.0.1 cổng 15432 | shop_writer / pg_writer |
| MySQL erp | 127.0.0.1 cổng 13306 | shop_reader / mysql_reader |
| [Doris](http://localhost:18030) | MySQL protocol cổng 19030 | shop_bi / doris_bi |
| [Airflow](http://localhost:18080) | 18080 | admin, file standalone_admin_password.txt bên trong /opt/airflow |
| [Superset](http://localhost:18088) | 18088 | admin / superset_admin |
| [MinIO](http://localhost:19001) | 19001 | storageadmin / minio_root |
| [Nessie](http://localhost:19120) | 19120 | Không xác thực, có quyền ghi catalog |
| [Grafana](http://localhost:13000) | 13000 | admin / grafana_admin |
| [Prometheus](http://localhost:19090) | 19090 | Không xác thực |
| [OpenMetadata](http://localhost:18585) | 18585 | admin@open-metadata.org / omd_admin |
| [Adminer](http://localhost:18081) | 18081 | Tài khoản nguồn |
| [Kafka UI](http://localhost:18082) | 18082 | Chỉ đọc, không xác thực |

Để xem mật khẩu Airflow tại máy lab, dùng `docker compose exec airflow cat /opt/airflow/standalone_admin_password.txt`. Với Power BI Desktop, dùng MySQL Connector/NET và [Power Query](bi/sales.pq) cùng tài khoản shop_bi. Phần này chưa được kiểm thử trên Windows.

## Phát triển

Mỗi thư mục có README riêng.

| Đường dẫn | Trách nhiệm |
|---|---|
| [dwh/](dwh/README.vi.md) | Kết nối, tạo giao dịch, Kafka consumer, nạp snapshot và đối chiếu |
| [infra/](infra/README.vi.md) | Script khởi tạo của từng dịch vụ, image Airflow và checksum JAR |
| [flink/](flink/README.vi.md) | SQL CDC và image có kiểm tra checksum connector |
| [dags/](dags/README.vi.md) | DAG Airflow và job Spark |
| [dbt/](dbt/README.vi.md) | Mô hình theo tầng, macro và kiểm thử SQL |
| [bi/](bi/README.vi.md) | Dashboard Superset và Power Query |
| [openmetadata/](openmetadata/README.vi.md) | Nạp metadata, dùng chung cho lab và CI |
| [tests/](tests/README.vi.md) | unit/ chạy độc lập, integration/ cần lab đang chạy |
| [tools/](tools/README.vi.md) | Tạo thông tin đăng nhập cho lab |
| [docs/](docs/README.vi.md) | Sơ đồ kiến trúc, hồ sơ quyết định (ADR) và ảnh giao diện |

```sh
make setup
make ci
# Sau khi kho và nguồn đã chạy
make permissions
```

CI kiểm tra Ruff, pytest, Docker Compose và dbt parse. Trên `main`, job thứ hai deploy mô tả và lineage của dbt lên OpenMetadata. Job được bỏ qua cho tới khi bạn đặt `OMD_HOST` và `OMD_TOKEN`, xem [openmetadata/](openmetadata/README.vi.md). Kiểm thử phân quyền cần database đang chạy. Dùng `uv lock` khi thay dependency, review và commit cả pyproject.toml lẫn uv.lock.
