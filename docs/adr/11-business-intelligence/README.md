# 11. Business intelligence

[Tiếng Việt](#11-báo-cáo-bi)

**Status:** Accepted · **Tools:** Apache Superset 4.1, Power BI Desktop

## Context

Gold tables need a dashboard that anyone running the lab can open, and a route for people who already work in Power BI.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Superset** (chosen, web) | Many chart types, SQL Lab, row-level security. Dashboards can be created by script | More complex to set up and use than Metabase | Apache 2.0 |
| **Power BI Desktop** (chosen, optional) | Very common in companies, strong data modelling | Windows only. Sharing with others needs a paid licence | Proprietary, free on the desktop |
| Metabase | Easiest for people who do not write SQL | Several governance features are in the paid edition | AGPL, plus a commercial part |
| Lightdash | Reads metrics directly from dbt | Doris support would need checking. Some features need a paid key | MIT, plus a commercial part |
| Redash | Quick SQL-to-chart tool | Fewer dashboard features | BSD 2-Clause |
| Tableau | Excellent visual exploration | Paid | Proprietary |

## Why these

- Superset connects to Doris with the MySQL protocol, through an account that can read Gold only.
- The whole dashboard is code in [bi/](../../../bi/README.md), so `make dashboard` rebuilds it on any machine.
- Power BI needs only one [Power Query file](../../../bi/sales.pq), which costs nothing to keep.

## Costs

- `make dashboard` overwrites manual edits to that dashboard.
- Superset uses SQLite for its own settings here, which is not suitable for several users.
- The Power BI connection has not been tested on Windows.

## Revisit when

Business users want to build their own charts (test Metabase), or metric definitions start to differ between tools (test Lightdash or a semantic layer).

Sources: [Superset databases](https://superset.apache.org/docs/databases/), [Power BI Desktop](https://learn.microsoft.com/power-bi/fundamentals/desktop-get-the-desktop), [Power BI licences](https://learn.microsoft.com/power-bi/fundamentals/end-user-license), [Metabase licence](https://github.com/metabase/metabase/blob/master/LICENSE.txt), [Lightdash](https://github.com/lightdash/lightdash)

# 11. Báo cáo BI

**Trạng thái:** Đã chọn · **Công cụ:** Apache Superset 4.1, Power BI Desktop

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
- Toàn bộ dashboard là mã trong [bi/](../../../bi/README.md), nên `make dashboard` dựng lại được trên máy bất kỳ.
- Power BI chỉ cần một [file Power Query](../../../bi/sales.pq), giữ lại không tốn gì.

## Đánh đổi

- `make dashboard` ghi đè các chỉnh sửa tay trên dashboard đó.
- Superset ở đây lưu cấu hình bằng SQLite, không phù hợp khi có nhiều người dùng.
- Kết nối Power BI chưa được kiểm thử trên Windows.

## Khi nào xem lại

Khi người dùng nghiệp vụ muốn tự tạo biểu đồ (thử Metabase), hoặc khi định nghĩa chỉ số bắt đầu lệch nhau giữa các công cụ (thử Lightdash hoặc một semantic layer).

Nguồn: [database Superset hỗ trợ](https://superset.apache.org/docs/databases/), [Power BI Desktop](https://learn.microsoft.com/power-bi/fundamentals/desktop-get-the-desktop), [giấy phép Power BI](https://learn.microsoft.com/power-bi/fundamentals/end-user-license), [giấy phép Metabase](https://github.com/metabase/metabase/blob/master/LICENSE.txt), [Lightdash](https://github.com/lightdash/lightdash)
