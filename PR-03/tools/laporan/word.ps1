# Memperbarui daftar isi dan mengekspor PDF memakai proses Word terpisah. Word yang sedang dibuka tidak disentuh.
param([string]$Akar, [int]$Hari = 1)
$ci=[Globalization.CultureInfo]'en-US'; $COM=[System.__ComObject]
$f="$Akar\final\LAPORAN_HARI$Hari.docx"; $o="$Akar\final\LAPORAN_HARI$Hari.pdf"
$lama=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
$w=New-Object -ComObject Word.Application; Start-Sleep 2
$baru=@(Get-Process WINWORD | ForEach-Object Id | Where-Object { $lama -notcontains $_ })
if ($baru.Count -ne 1) { 'Proses Word baru tidak dikenali; berhenti'; return }
try {
  [void]$COM.InvokeMember('DisplayAlerts','SetProperty',$null,$w,@(0),$ci)
  $ds=$COM.InvokeMember('Documents','GetProperty',$null,$w,$null,$ci)
  $d=$COM.InvokeMember('Open','InvokeMethod',$null,$ds,@($f,$false,$false,$false),$ci)
  if ($Hari -lt 3) { $tocs=$COM.InvokeMember('TablesOfContents','GetProperty',$null,$d,$null,$ci); $toc=$COM.InvokeMember('Item','InvokeMethod',$null,$tocs,@(1),$ci); [void]$COM.InvokeMember('Update','InvokeMethod',$null,$toc,$null,$ci) }
  "halaman $($COM.InvokeMember('ComputeStatistics','InvokeMethod',$null,$d,@(2),$ci))"
  [void]$COM.InvokeMember('Save','InvokeMethod',$null,$d,$null,$ci); [void]$COM.InvokeMember('ExportAsFixedFormat','InvokeMethod',$null,$d,@($o,17),$ci); [void]$COM.InvokeMember('Close','InvokeMethod',$null,$d,@($false),$ci)
} catch { "GAGAL baris $($_.InvocationInfo.ScriptLineNumber): $($_.Exception.Message)" }
finally { try { [void]$COM.InvokeMember('Quit','InvokeMethod',$null,$w,@($false),$ci) } catch {}; Start-Sleep 2; Get-Process -Id $baru[0] -ErrorAction SilentlyContinue | Stop-Process -Force -Confirm:$false }
