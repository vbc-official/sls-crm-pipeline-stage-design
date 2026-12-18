#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="183"
SKILL_SLUG="sls-crm-pipeline-stage-design"
REPO_URL="https://github.com/vbc-official/sls-crm-pipeline-stage-design.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Đặc thù quy trình bán hàng" "Mô hình B2B phức tạp, B2B SMB hay B2C giá trị cao; chu kỳ bán trung bình (7 ngày, 30 ngày hay 90+ ngày)."
  printf '  - %s: %s\n' "Các cột mốc thực tế của khách hàng" "Khách hàng thường trải qua những bước nào từ lúc hỏi mua đến lúc ký hợp đồng/thanh toán."
  printf '  - %s: %s\n' "Phần mềm CRM đang dùng" "Nền tảng CRM dự kiến cấu hình và khả năng tự động hóa (Automation) của hệ thống."
  printf '  - %s: %s\n' "Dữ liệu lịch sử chuyển đổi" "Tỷ lệ thắng trung bình và các bước thường bị tắc nghẽn nhất trong 6 tháng qua."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sơ đồ Pipeline 5-7 giai đoạn kèm Định nghĩa, Tiêu chí chuyển bước, Xác suất thắng và Thời hạn tối đa (SLA)."
  printf '%s\n' "2. [ ] Danh sách trường dữ liệu bắt buộc (Required Fields) tương ứng từng bước trên CRM."
  printf '%s\n' "3. [ ] Bộ danh mục Lý do thắng/thua chuẩn hóa (Win/Loss Reasons)."
  printf '%s\n' "4. [ ] Tài liệu hướng dẫn nhân viên Sales thao tác cập nhật Pipeline hàng ngày."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
