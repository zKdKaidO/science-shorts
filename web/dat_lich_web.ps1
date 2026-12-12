# Tự bật bảng điều khiển web (web/may_chu.py) khi đăng nhập Windows, và (nếu đã cấu hình) Cloudflare Tunnel.
# Chạy (không cần admin):  powershell -ExecutionPolicy Bypass -File web\dat_lich_web.ps1
# Gỡ:  Unregister-ScheduledTask -TaskName "ScienceShorts-Web" -Confirm:$false
#      Unregister-ScheduledTask -TaskName "ScienceShorts-Tunnel" -Confirm:$false
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$py = (& py -3.9 -c "import sys;print(sys.executable)").Trim()
$pyw = Join-Path (Split-Path $py) "pythonw.exe"
if (-not (Test-Path $pyw)) { throw "Không thấy pythonw.exe cạnh $py" }
$user = "$env:USERDOMAIN\$env:USERNAME"
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Seconds 0) -MultipleInstances IgnoreNew `
    -RestartCount 5 -RestartInterval (New-TimeSpan -Minutes 1)
$principal = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
$logon = New-ScheduledTaskTrigger -AtLogOn -User $user
$logon.Delay = "PT30S"

$web = New-ScheduledTaskAction -Execute $pyw -Argument ('"{0}"' -f (Join-Path $root "web\may_chu.py")) -WorkingDirectory $root
Register-ScheduledTask -TaskName "ScienceShorts-Web" -Action $web -Trigger $logon -Settings $settings `
    -Principal $principal -Description "Bảng điều khiển science-shorts tại http://127.0.0.1:8765" -Force | Out-Null
Write-Output "Đã đặt ScienceShorts-Web"

$cfg = Join-Path $env:USERPROFILE ".cloudflared\science-shorts.yml"
$cf = "C:\Program Files (x86)\cloudflared\cloudflared.exe"
if ((Test-Path $cfg) -and (Test-Path $cf)) {
    $tun = New-ScheduledTaskAction -Execute $pyw -Argument ('"{0}"' -f (Join-Path $root "web\chay_tunnel.py")) -WorkingDirectory $root
    $logon2 = New-ScheduledTaskTrigger -AtLogOn -User $user
    $logon2.Delay = "PT45S"
    Register-ScheduledTask -TaskName "ScienceShorts-Tunnel" -Action $tun -Trigger $logon2 -Settings $settings `
        -Principal $principal -Description "Cloudflare Tunnel shorts.zkd.id.vn -> 127.0.0.1:8765" -Force | Out-Null
    Write-Output "Đã đặt ScienceShorts-Tunnel"
} else {
    Write-Output "Chưa có $cfg nên chưa đặt tunnel"
}
