#!/usr/bin/env python3
"""Python runner and input validator for sls-crm-pipeline-stage-design."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "183",
  "slug": "sls-crm-pipeline-stage-design",
  "title": "Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước",
  "description": "Xây dựng cấu trúc các giai đoạn phễu bán hàng (Sales Pipeline Stages) trên CRM gắn với hành vi xác thực của khách hàng, định nghĩa rõ điều kiện đầu vào/đầu ra (Exit Criteria), xác suất thắng và thời gian tối đa tại mỗi bước.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Đặc thù quy trình bán hàng",
      "detail": "Mô hình B2B phức tạp, B2B SMB hay B2C giá trị cao; chu kỳ bán trung bình (7 ngày, 30 ngày hay 90+ ngày)."
    },
    {
      "field": "Các cột mốc thực tế của khách hàng",
      "detail": "Khách hàng thường trải qua những bước nào từ lúc hỏi mua đến lúc ký hợp đồng/thanh toán."
    },
    {
      "field": "Phần mềm CRM đang dùng",
      "detail": "Nền tảng CRM dự kiến cấu hình và khả năng tự động hóa (Automation) của hệ thống."
    },
    {
      "field": "Dữ liệu lịch sử chuyển đổi",
      "detail": "Tỷ lệ thắng trung bình và các bước thường bị tắc nghẽn nhất trong 6 tháng qua."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân tách các phễu riêng biệt theo mô hình kinh doanh",
      "actions": [
        "Tách riêng Pipeline Bán mới (New Business), Pipeline Gia hạn/Mở rộng (Renewal/Expansion) hoặc Pipeline Kênh đại lý nếu quy trình khác nhau.",
        "Giới hạn mỗi Pipeline từ 5 đến 7 giai đoạn hoạt động (Active Stages) cộng với 2 trạng thái kết thúc (Closed-Won, Closed-Lost)."
      ]
    },
    {
      "stepTitle": "Đặt tên giai đoạn và định nghĩa Tiêu chí chuyển bước (Exit Criteria)",
      "actions": [
        "Đặt tên giai đoạn ngắn gọn, rõ ràng (ví dụ: 1. Qualified -> 2. Discovery Done -> 3. Demo/Solution -> 4. Proposal Sent -> 5. Negotiation -> 6. Won/Lost).",
        "Quy định Tiêu chí thoát (Exit Criteria) bắt buộc có bằng chứng từ khách hàng (ví dụ: chỉ chuyển sang Proposal Sent khi khách đã chốt phạm vi và hẹn ngày duyệt báo giá)."
      ]
    },
    {
      "stepTitle": "Gán Xác suất thắng (Win Probability) và Giới hạn thời gian (SLA)",
      "actions": [
        "Tính hoặc ước lượng xác suất thắng cho từng bước (ví dụ: Qualified 10%, Discovery 25%, Demo 40%, Proposal 60%, Negotiation 80%) phục vụ dự báo doanh số có trọng số.",
        "Đặt ngưỡng cảnh báo Deal ứ đọng (Stagnation Limit) theo số ngày tối đa ở mỗi bước (ví dụ: quá 14 ngày ở bước Proposal chưa phản hồi phải gắn cờ cảnh báo)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa danh mục Lý do thua (Closed-Lost Reasons)",
      "actions": [
        "Thiết lập danh sách chọn bắt buộc (Dropdown) khi đóng deal thất bại: Giá/Ngân sách, Chọn đối thủ, Không đủ tính năng, Im lặng/Mất liên lạc, Hoãn kế hoạch.",
        "Cấm để trống lý do thua để làm dữ liệu đầu vào cho việc cải tiến sản phẩm và Battlecard."
      ]
    },
    {
      "stepTitle": "Cấu hình trường bắt buộc và tự động hóa trên CRM",
      "actions": [
        "Thiết lập các trường bắt buộc phải điền (Required Fields) khi kéo thẻ deal sang giai đoạn mới trên CRM.",
        "Tạo quy tắc nhắc việc tự động cho Sales khi deal chạm ngưỡng cảnh báo thời gian."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc Vàng chuyển bước: Hành động của Sales (như 'đã gửi email báo giá') KHÔNG phải là tiêu chí chuyển bước; cam kết của khách hàng ('khách xác nhận nhận báo giá và hẹn ngày phản hồi') mới là tiêu chí hợp lệ.",
    "Doanh số dự báo có trọng số (Weighted Forecast) = Tổng (Giá trị Deal i x Xác suất thắng của giai đoạn chứa Deal i).",
    "Số lượng giai đoạn tối ưu: 5-7 bước (quá ít < 4 bước sẽ không nhìn thấy điểm nghẽn; quá nhiều > 8 bước khiến Sales ngại cập nhật CRM)."
  ],
  "pitfalls": [
    "Cho phép Sales kéo deal lên giai đoạn '90% chốt' chỉ vì cảm tính dù chưa gặp được người duyệt chi hoặc chưa gửi hợp đồng mẫu.",
    "Để hàng chục deal 'xác sống' (Zombie Deals) nằm im 3-6 tháng trong Pipeline làm phình to con số dự báo ảo.",
    "Gộp chung quy trình bán lẻ 3 ngày và quy trình bán dự án B2B 90 ngày vào cùng một Pipeline duy nhất."
  ],
  "checklist": [
    "Sơ đồ Pipeline 5-7 giai đoạn kèm Định nghĩa, Tiêu chí chuyển bước, Xác suất thắng và Thời hạn tối đa (SLA).",
    "Danh sách trường dữ liệu bắt buộc (Required Fields) tương ứng từng bước trên CRM.",
    "Bộ danh mục Lý do thắng/thua chuẩn hóa (Win/Loss Reasons).",
    "Tài liệu hướng dẫn nhân viên Sales thao tác cập nhật Pipeline hàng ngày."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
