# Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-crm-pipeline-stage-design` | **Giấy phép:** MIT

Xây dựng cấu trúc các giai đoạn phễu bán hàng (Sales Pipeline Stages) trên CRM gắn với hành vi xác thực của khách hàng, định nghĩa rõ điều kiện đầu vào/đầu ra (Exit Criteria), xác suất thắng và thời gian tối đa tại mỗi bước.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Pipeline trên CRM hiện tại có quá nhiều giai đoạn mơ hồ (ví dụ: 'Đang theo dõi', 'Tiềm năng', 'Đang trao đổi') khiến dự báo doanh số sai lệch.
- Mỗi nhân viên Sales tự hiểu một kiểu về tiến độ deal, dẫn đến báo cáo lạc quan ảo dù khách hàng chưa hề cam kết gì.
- Doanh nghiệp mới triển khai CRM (HubSpot, Salesforce, Pipedrive, Getfly, Bitrix24, Odoo) và cần thiết kế quy trình bán hàng chuẩn.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-crm-pipeline-stage-design` để thực hiện: Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nguyên tắc thiết kế Pipeline lấy hành động cam kết của người mua (Buyer-centric Exit Criteria) làm mốc chuyển bước thay vì hành động của người bán.
- Chuẩn quản trị Pipeline B2B/B2C: Tối ưu 5-7 giai đoạn tuyến tính từ Thẩm định (Qualification) đến Đóng deal (Closed-Won/Closed-Lost).
- Chỉ số vận hành phễu: Conversion Rate theo từng bước, Sales Cycle Length, Deal Aging (tuổi thọ deal).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Đặc thù quy trình bán hàng** | Mô hình B2B phức tạp, B2B SMB hay B2C giá trị cao; chu kỳ bán trung bình (7 ngày, 30 ngày hay 90+ ngày). |
| **Các cột mốc thực tế của khách hàng** | Khách hàng thường trải qua những bước nào từ lúc hỏi mua đến lúc ký hợp đồng/thanh toán. |
| **Phần mềm CRM đang dùng** | Nền tảng CRM dự kiến cấu hình và khả năng tự động hóa (Automation) của hệ thống. |
| **Dữ liệu lịch sử chuyển đổi** | Tỷ lệ thắng trung bình và các bước thường bị tắc nghẽn nhất trong 6 tháng qua. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Đặc thù quy trình bán hàng": "<Mô hình B2B phức tạp, B2B SMB hay B2C giá trị ca>",
  "Các cột mốc thực tế của khách hàng": "<Khách hàng thường trải qua những bước nào từ lúc>",
  "Phần mềm CRM đang dùng": "<Nền tảng CRM dự kiến cấu hình và khả năng tự độn>",
  "Dữ liệu lịch sử chuyển đổi": "<Tỷ lệ thắng trung bình và các bước thường bị tắc>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân tách các phễu riêng biệt theo mô hình kinh doanh
  - Tách riêng Pipeline Bán mới (New Business), Pipeline Gia hạn/Mở rộng (Renewal/Expansion) hoặc Pipeline Kênh đại lý nếu quy trình khác nhau.
  - Giới hạn mỗi Pipeline từ 5 đến 7 giai đoạn hoạt động (Active Stages) cộng với 2 trạng thái kết thúc (Closed-Won, Closed-Lost).

### Bước 2: Đặt tên giai đoạn và định nghĩa Tiêu chí chuyển bước (Exit Criteria)
  - Đặt tên giai đoạn ngắn gọn, rõ ràng (ví dụ: 1. Qualified -> 2. Discovery Done -> 3. Demo/Solution -> 4. Proposal Sent -> 5. Negotiation -> 6. Won/Lost).
  - Quy định Tiêu chí thoát (Exit Criteria) bắt buộc có bằng chứng từ khách hàng (ví dụ: chỉ chuyển sang Proposal Sent khi khách đã chốt phạm vi và hẹn ngày duyệt báo giá).

### Bước 3: Gán Xác suất thắng (Win Probability) và Giới hạn thời gian (SLA)
  - Tính hoặc ước lượng xác suất thắng cho từng bước (ví dụ: Qualified 10%, Discovery 25%, Demo 40%, Proposal 60%, Negotiation 80%) phục vụ dự báo doanh số có trọng số.
  - Đặt ngưỡng cảnh báo Deal ứ đọng (Stagnation Limit) theo số ngày tối đa ở mỗi bước (ví dụ: quá 14 ngày ở bước Proposal chưa phản hồi phải gắn cờ cảnh báo).

### Bước 4: Chuẩn hóa danh mục Lý do thua (Closed-Lost Reasons)
  - Thiết lập danh sách chọn bắt buộc (Dropdown) khi đóng deal thất bại: Giá/Ngân sách, Chọn đối thủ, Không đủ tính năng, Im lặng/Mất liên lạc, Hoãn kế hoạch.
  - Cấm để trống lý do thua để làm dữ liệu đầu vào cho việc cải tiến sản phẩm và Battlecard.

### Bước 5: Cấu hình trường bắt buộc và tự động hóa trên CRM
  - Thiết lập các trường bắt buộc phải điền (Required Fields) khi kéo thẻ deal sang giai đoạn mới trên CRM.
  - Tạo quy tắc nhắc việc tự động cho Sales khi deal chạm ngưỡng cảnh báo thời gian.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc Vàng chuyển bước: Hành động của Sales (như 'đã gửi email báo giá') KHÔNG phải là tiêu chí chuyển bước; cam kết của khách hàng ('khách xác nhận nhận báo giá và hẹn ngày phản hồi') mới là tiêu chí hợp lệ.
- Doanh số dự báo có trọng số (Weighted Forecast) = Tổng (Giá trị Deal i x Xác suất thắng của giai đoạn chứa Deal i).
- Số lượng giai đoạn tối ưu: 5-7 bước (quá ít < 4 bước sẽ không nhìn thấy điểm nghẽn; quá nhiều > 8 bước khiến Sales ngại cập nhật CRM).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cho phép Sales kéo deal lên giai đoạn '90% chốt' chỉ vì cảm tính dù chưa gặp được người duyệt chi hoặc chưa gửi hợp đồng mẫu.
- [!] Để hàng chục deal 'xác sống' (Zombie Deals) nằm im 3-6 tháng trong Pipeline làm phình to con số dự báo ảo.
- [!] Gộp chung quy trình bán lẻ 3 ngày và quy trình bán dự án B2B 90 ngày vào cùng một Pipeline duy nhất.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ Pipeline 5-7 giai đoạn kèm Định nghĩa, Tiêu chí chuyển bước, Xác suất thắng và Thời hạn tối đa (SLA).
- [ ] Danh sách trường dữ liệu bắt buộc (Required Fields) tương ứng từng bước trên CRM.
- [ ] Bộ danh mục Lý do thắng/thua chuẩn hóa (Win/Loss Reasons).
- [ ] Tài liệu hướng dẫn nhân viên Sales thao tác cập nhật Pipeline hàng ngày.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-crm-pipeline-stage-design.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-crm-pipeline-stage-design` (Windows) hoặc `~/.gemini/config/plugins/sls-crm-pipeline-stage-design` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-crm-pipeline-stage-design/` vào `.agents/skills/sls-crm-pipeline-stage-design` hoặc `.claude/skills/sls-crm-pipeline-stage-design`.

### Cấu trúc tệp trong Repository
```text
sls-crm-pipeline-stage-design/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-crm-pipeline-stage-design/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
