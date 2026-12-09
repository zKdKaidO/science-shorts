# Đặt lịch cho cong_cu/thu_thap.py: chạy 1 phút sau khi đăng nhập, và 7:00 mỗi sáng (nếu máy đang ngủ thì chạy ngay khi thức).
# Script tự bỏ qua nếu hôm nay đã quét (--neu-chua-chay), nên mỗi ngày chỉ quét một lần, lần sớm nhất.
# Chạy (không cần quyền admin):   powershell -ExecutionPolicy Bypass -File cong_cu\dat_lich_thu_thap.ps1
# Gỡ lịch:                         Unregister-ScheduledTask -TaskName "ScienceShorts-ThuThapTin" -Confirm:$false
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$py = (& py -3.9 -c "import sys;print(sys.executable)").Trim()
$pyw = Join-Path (Split-Path $py) "pythonw.exe"
if (-not (Test-Path $pyw)) { throw "Không thấy pythonw.exe cạnh $py" }

$action = New-ScheduledTaskAction -Execute $pyw `
    -Argument ('"{0}" --neu-chua-chay --mo' -f (Join-Path $root "cong_cu\thu_thap.py")) `
    -WorkingDirectory $root
$logon = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
$logon.Delay = "PT1M"
$sang = New-ScheduledTaskTrigger -Daily -At 7:00am
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 15) -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName "ScienceShorts-ThuThapTin" -Action $action -Trigger @($logon, $sang) `
    -Settings $settings -Principal $principal `
    -Description "Quét tin cho kênh science-shorts (cong_cu/thu_thap.py), mỗi ngày một lần." -Force | Out-Null
Write-Output "Đã đặt lịch ScienceShorts-ThuThapTin: $pyw"
