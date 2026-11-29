import json
import subprocess
from pathlib import Path

POWERBI_DIR = Path(r"D:\TradeSight-Export-Analytics\powerbi")

def refresh_all():
    port = 51987
    ps_code = f"""
Add-Type -Path "C:\\Program Files\\WindowsApps\\Microsoft.MicrosoftPowerBIDesktop_2.160.1151.0_x64__8wekyb3d8bbwe\\bin\\Microsoft.PowerBI.AdomdClient.dll" -ErrorAction SilentlyContinue
$conn = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:{port};")
$conn.Open()
$dbName = $conn.Database

$refreshObj = [ordered]@{{
    "refresh" = [ordered]@{{
        "type" = "full"
        "objects" = @(
            [ordered]@{{ "database" = $dbName; "table" = "Dim_Customers" }},
            [ordered]@{{ "database" = $dbName; "table" = "Dim_Date" }},
            [ordered]@{{ "database" = $dbName; "table" = "Dim_Products" }},
            [ordered]@{{ "database" = $dbName; "table" = "Dim_Proposed_Markets" }},
            [ordered]@{{ "database" = $dbName; "table" = "Fact_Orders" }}
        )
    }}
}}

$cmd = $conn.CreateCommand()
$cmd.CommandText = ($refreshObj | ConvertTo-Json -Depth 10)
try {{
    $res = $cmd.Execute()
    Write-Output "REFRESH_SUCCESS"
}} catch {{
    Write-Output ("REFRESH_ERROR: " + $_.Exception.Message)
}}
$conn.Close()
"""
    ps_file = POWERBI_DIR / "run_refresh.ps1"
    ps_file.write_text(ps_code, encoding="utf-8")
    p = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(ps_file)], capture_output=True, text=True)
    print("STDOUT:", p.stdout)
    if p.stderr:
        print("STDERR:", p.stderr)

if __name__ == "__main__":
    refresh_all()
