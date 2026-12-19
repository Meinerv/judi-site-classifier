
$OutputFile = "monitoring.csv"

# Lokasi kubectl
$Kubectl = "C:\Users\modern 14\AppData\Local\Programs\DockerDesktop\resources\bin\kubectl.exe"

# Header CSV
"timestamp,pod,container,cpu,memory" | Set-Content $OutputFile

Write-Host "Monitoring dimulai..."

for ($i = 1; $i -le 12; $i++) {

    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

    $data = & $Kubectl top pods --containers --no-headers

    foreach ($line in $data) {
        $parts = $line -split '\s+'

        if ($parts.Length -ge 4) {
            "$timestamp,$($parts[0]),$($parts[1]),$($parts[2]),$($parts[3])" |
                Add-Content $OutputFile
        }
    }

    Write-Host "Pengambilan data ke-$i selesai."

    if ($i -lt 12) {
        Start-Sleep -Seconds 15
    }
}

Write-Host "Monitoring selesai. Hasil tersimpan di $OutputFile"