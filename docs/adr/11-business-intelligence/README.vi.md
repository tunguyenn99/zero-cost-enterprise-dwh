# 11. Báo cáo BI

[English](README.md) · **Tiếng Việt**

**Trạng thái:** Đã chọn · **Công cụ:** Apache Superset 4.1, Power BI Desktop

![Đã chọn: Superset, Power BI. So sánh với: Metabase, Lightdash, Redash, Tableau](../images/11-tools.vi.png)

## Kiến thức nền

**BI (Business Intelligence)** là biến dữ liệu thành biểu đồ và báo cáo để ra quyết định. Đây là đoạn cuối của đường ống, nơi người dùng thật sự nhìn thấy kết quả.

Một dashboard tốt bắt đầu từ câu hỏi, không phải từ biểu đồ:

| Câu hỏi | Biểu đồ hợp | Bảng Gold |
|---|---|---|
| Doanh thu thay đổi ra sao theo thời gian? | Đường | `sales_by_day` |
| Ngành hàng nào lớn nhất? | Cột | `monthly_category` |
| Khách có quay lại không? | Bản đồ nhiệt | `cohort_retention` |

Công cụ BI không giữ dữ liệu của báo cáo. Khi bạn mở dashboard, Superset gửi câu SQL tới Doris rồi vẽ kết quả trả về (có thể dùng lại kết quả vừa lưu tạm). Vì vậy chỉ số nên được tính sẵn ở Gold: mọi báo cáo dùng chung một công thức, không có chuyện hai báo cáo ra hai con số doanh thu.

| Thuật ngữ | Nghĩa dễ hiểu |
|---|---|
| Metric (chỉ số) | Con số cần đo, ví dụ doanh thu |
| Dimension (chiều) | Cách chia con số đó: theo ngày, thành phố, ngành hàng |
| Dataset | Bảng hoặc câu truy vấn mà biểu đồ dùng |
| RFM | Chia nhóm khách theo lần mua gần nhất, số lần mua và số tiền |
| Cohort | Nhóm khách có chung thời điểm bắt đầu, ví dụ cùng mua lần đầu tháng 9 |
| Semantic layer | Nơi định nghĩa chỉ số một lần cho mọi công cụ dùng chung |

**Thử ngay:** chạy `make bi` và `make dashboard`, mở http://localhost:18088, lọc một thành phố ở tab Tổng quan và xem con số nào thay đổi.

### Trong lab

![Tab Tổng quan của dashboard Superset](../../screenshots/superset-overview.png)

*Tab Tổng quan của dashboard Superset.*

![Tab Khách hàng: các nhóm RFM và bản đồ nhiệt cohort](../../screenshots/superset-customers.png)

*Tab Khách hàng: các nhóm RFM và bản đồ nhiệt cohort.*

## Bối cảnh

Các bảng Gold cần một dashboard mà ai chạy lab cũng mở được, và một lối vào cho người đã quen Power BI.

## So sánh

| Lựa chọn | Điểm mạnh | Điểm yếu với lab này | Giấy phép |
|---|---|---|---|
| **Superset** (chọn, trên web) | Nhiều loại biểu đồ, có SQL Lab, phân quyền theo dòng. Tạo được dashboard bằng script | Cài đặt và sử dụng phức tạp hơn Metabase | Apache 2.0 |
| **Power BI Desktop** (chọn, tùy chọn) | Rất phổ biến trong công ty, mạnh về mô hình dữ liệu | Chỉ chạy trên Windows. Chia sẻ cho người khác cần giấy phép trả phí | Độc quyền, bản desktop miễn phí |
| Metabase | Dễ nhất cho người không viết SQL | Nhiều tính năng quản trị nằm ở bản trả phí | AGPL, kèm phần thương mại |
| Lightdash | Đọc chỉ số trực tiếp từ dbt | Phải kiểm tra có hỗ trợ Doris không. Một số tính năng cần khóa trả phí | MIT, kèm phần thương mại |
| Redash | Từ SQL ra biểu đồ rất nhanh | Ít tính năng dashboard hơn | BSD 2-Clause |
| Tableau | Khám phá dữ liệu trực quan rất tốt | Trả phí | Độc quyền |

## Lí do chọn

- Superset kết nối Doris bằng giao thức MySQL, qua tài khoản chỉ đọc được Gold.
- Toàn bộ dashboard là mã trong [bi/](../../../bi/README.vi.md), nên `make dashboard` dựng lại được trên máy bất kỳ.
- Power BI chỉ cần một [file Power Query](../../../bi/sales.pq), giữ lại không tốn gì.

## Đánh đổi

- `make dashboard` ghi đè các chỉnh sửa tay trên dashboard đó.
- Superset ở đây lưu cấu hình bằng SQLite, không phù hợp khi có nhiều người dùng.
- Kết nối Power BI chưa được kiểm thử trên Windows.

## Khi nào xem lại

Khi người dùng nghiệp vụ muốn tự tạo biểu đồ (thử Metabase), hoặc khi định nghĩa chỉ số bắt đầu lệch nhau giữa các công cụ (thử Lightdash hoặc một semantic layer).

Nguồn: [database Superset hỗ trợ](https://superset.apache.org/docs/databases/), [Power BI Desktop](https://learn.microsoft.com/power-bi/fundamentals/desktop-get-the-desktop), [giấy phép Power BI](https://learn.microsoft.com/power-bi/fundamentals/end-user-license), [giấy phép Metabase](https://github.com/metabase/metabase/blob/master/LICENSE.txt), [Lightdash](https://github.com/lightdash/lightdash)
