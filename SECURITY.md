# Phạm vi bảo mật

Lab chỉ dành cho máy cá nhân và dữ liệu giả. Không kết nối trực tiếp với hệ thống sản xuất. Không mở cổng ra mạng ngoài hoặc đặt trên máy dùng chung. Người quản trị Docker có thể đọc khóa, truy cập volume và thay đổi container.

## Thông tin đăng nhập

- `make secrets` tạo khóa ngẫu nhiên riêng cho từng tài khoản còn thiếu. Thư mục `.local/secrets` có quyền 0700. File bên trong có quyền đọc cho các UID khác nhau trong container, vì vậy luôn giữ thư mục cha riêng tư. Docker Compose chỉ mount file được khai báo cho từng service vào /run/secrets.
- Không commit, chụp ảnh, gửi log có chứa khóa, hoặc đưa .local vào build context. Đây là file cục bộ dạng rõ. Khi sao lưu ra ngoài máy, mã hóa cả khóa và dữ liệu. Không chia sẻ bản sao lưu cùng mã nguồn.
- Giữ nguyên bộ khóa khi tạo lại container. Đổi file đơn thuần không đổi mật khẩu trong database đã khởi tạo. Không chạy lại make secrets để khắc phục mất khóa. Khôi phục đúng bộ khóa của volume trước.
- Khi cần đổi khóa, dừng các client dùng khóa đó, sao lưu, đổi mật khẩu tại dịch vụ bằng công cụ quản trị của dịch vụ, thay file cùng tên và tạo lại các container sử dụng file. Kiểm tra lại quyền và sức khỏe trước khi bật ghi. Với khóa mã hóa Superset và Fernet của Airflow, phải luân chuyển và mã hóa lại metadata theo quy trình riêng của từng ứng dụng.
- Nếu nâng cấp lab cũ có volume nhưng chưa có bộ khóa, hãy sao lưu và di chuyển tài khoản trước khi khởi động bản này. Script init PostgreSQL và MySQL chỉ chạy với volume trống.

- `.env` chỉ chứa cổng và tên image. Không đặt mật khẩu vào `.env` hoặc `.env.example`. Unit test kiểm tra file mẫu khớp với các biến trong compose.yaml.

- OpenMetadata đi kèm mật khẩu admin, khóa ký JWT và khóa Fernet công khai trong mã nguồn. Lab thay cả ba. Mật khẩu admin mặc định chỉ tồn tại trong vài giây ở lần khởi động đầu, trước khi `make openmetadata` thay nó. Trong lúc đó cổng chỉ mở trên 127.0.0.1.
- Token `OMD_TOKEN` cho phép ghi metadata. Đặt trong environment `openmetadata` của GitHub, giới hạn cho nhánh main. Không gắn self-hosted runner vào repo public.

## Ranh giới truy cập

| Tác vụ | Quyền được cấp |
|---|---|
| Faker | PostgreSQL shop_writer được đọc và thêm khách hàng, thao tác đơn hàng. MySQL shop_writer được đọc, thêm, cập nhật sản phẩm |
| CDC | PostgreSQL shop_cdc có quyền replication và đọc orders. Hai publication chỉ chứa orders. Quyền replication vẫn nhạy cảm, không dùng chung với người dùng BI |
| Flink và Kafka sink | Doris shop_load được đọc và nạp bronze.orders |
| Spark | MySQL shop_reader đọc products. Doris shop_batch nạp sản phẩm, đọc đơn. spark-writer thao tác object trong archive/warehouse |
| dbt | shop_dbt đọc Bronze, tạo và thay đổi mô hình trong Silver và Gold |
| BI | shop_bi chỉ đọc Gold |
| Airflow | Ngoài quyền của Spark, còn giữ khóa shop_dbt để chạy dbt_build |
| Giám sát | PostgreSQL shop_monitor chỉ đọc orders. Doris shop_monitor chỉ đọc bronze.orders và gold.daily_sales |
| OpenMetadata | shop_catalog chỉ đọc Bronze, Silver, Gold. CI chỉ giữ token của ingestion bot, không có tài khoản database |
| Khởi tạo | Công cụ bootstrap và snapshot trên máy chủ dùng Doris root cho DDL. Không chạy các lệnh này trong job thường ngày |

Các cổng đã publish chỉ bind 127.0.0.1. Mọi container chạy với no-new-privileges. Cổng Nessie không có xác thực, nên bất kỳ tiến trình nào trên máy cũng có thể sửa catalog khi dịch vụ đang bật. Mạng nội bộ vẫn dùng chung giữa các container. Kafka, Kafka Connect, Kafka UI, Prometheus và Nessie chưa được bảo vệ bởi TLS hoặc xác thực đầy đủ. Lần khởi tạo đầu tiên của Doris dùng tài khoản mặc định của image cho tới khi script đặt mật khẩu và kiểm tra health thành công. Không chạy container không tin cậy trong mạng của lab.

## Kiểm tra và phục hồi

1. Chạy `make ci` trước khi đẩy mã. CI không dùng khóa thật. Chạy thêm `make permissions` trên lab và `make cdc-test` khi đã bật một luồng CDC.
2. `make stop` giữ volume. Không dùng down -v hoặc volume prune nếu còn cần dữ liệu. Sao lưu đồng bộ volume FE và BE của Doris, đồng thời giữ catalog Nessie với object MinIO tương ứng.
3. Theo dõi replication slot và dung lượng WAL khi dừng CDC. Lab đặt giới hạn 512 MB và không lưu checkpoint Flink bền vững. Chạy lại snapshot khi slot mất WAL hoặc khi nghi ngờ thiếu sự kiện.
4. Airflow standalone và Superset dùng SQLite cho metadata. Thư viện và image có phiên bản cố định ở nhiều vị trí nhưng chưa có quy trình vá tự động hoặc kiểm định bảo mật production. Rà soát dependency, image và quyền mạng trước khi triển khai ở môi trường khác.
