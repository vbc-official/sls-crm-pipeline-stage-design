<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-crm-pipeline-stage-design.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-crm-pipeline-stage-design'
)

$ErrorActionPreference = 'Stop'
$SkillId = '183'
$SkillSlug = 'sls-crm-pipeline-stage-design'
$RepoUrl = 'https://github.com/vbc-official/sls-crm-pipeline-stage-design.git'

$RequiredInputs = @(
    @{ Field = 'Đặc thù quy trình bán hàng'; Detail = 'Mô hình B2B phức tạp, B2B SMB hay B2C giá trị cao; chu kỳ bán trung bình (7 ngày, 30 ngày hay 90+ ngày).' },
    @{ Field = 'Các cột mốc thực tế của khách hàng'; Detail = 'Khách hàng thường trải qua những bước nào từ lúc hỏi mua đến lúc ký hợp đồng/thanh toán.' },
    @{ Field = 'Phần mềm CRM đang dùng'; Detail = 'Nền tảng CRM dự kiến cấu hình và khả năng tự động hóa (Automation) của hệ thống.' },
    @{ Field = 'Dữ liệu lịch sử chuyển đổi'; Detail = 'Tỷ lệ thắng trung bình và các bước thường bị tắc nghẽn nhất trong 6 tháng qua.' }
)
$Checklist = @(
    'Sơ đồ Pipeline 5-7 giai đoạn kèm Định nghĩa, Tiêu chí chuyển bước, Xác suất thắng và Thời hạn tối đa (SLA).',
    'Danh sách trường dữ liệu bắt buộc (Required Fields) tương ứng từng bước trên CRM.',
    'Bộ danh mục Lý do thắng/thua chuẩn hóa (Win/Loss Reasons).',
    'Tài liệu hướng dẫn nhân viên Sales thao tác cập nhật Pipeline hàng ngày.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế các giai đoạn phễu bán hàng (CRM Pipeline) và tiêu chí chuyển bước'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
