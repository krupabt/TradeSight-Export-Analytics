import json
import subprocess
from pathlib import Path

POWERBI_DIR = Path(r"D:\TradeSight-Export-Analytics\powerbi")
BIM_PATH = POWERBI_DIR / "TradeSight_Analytics.Dataset" / "model.bim"

def get_msmdsrv_info():
    # Find listening port of msmdsrv
    ps_find = """
    $p = (Get-Process msmdsrv -ErrorAction SilentlyContinue).Id
    if (-not $p) { Write-Output "NOT_RUNNING"; exit }
    $conn = Get-NetTCPConnection -State Listen | Where-Object { $_.OwningProcess -eq $p -and $_.LocalAddress -eq '127.0.0.1' } | Select-Object -First 1
    Write-Output $conn.LocalPort
    """
    res = subprocess.run(["powershell", "-Command", ps_find], capture_output=True, text=True)
    out = res.stdout.strip()
    if not out or out == "NOT_RUNNING":
        raise RuntimeError("msmdsrv is not running")
    port = int(out.split()[-1])
    return port

def deploy():
    port = get_msmdsrv_info()
    print(f"msmdsrv active on port: {port}")
    
    # Read model.bim
    bim_content = json.loads(BIM_PATH.read_text(encoding="utf-8"))
    
    # Create PowerShell script to deploy via AdomdClient
    deploy_ps1 = POWERBI_DIR / "deploy_active.ps1"
    
    ps_script = f"""
Add-Type -Path "C:\\Program Files\\WindowsApps\\Microsoft.MicrosoftPowerBIDesktop_2.160.1151.0_x64__8wekyb3d8bbwe\\bin\\Microsoft.PowerBI.AdomdClient.dll" -ErrorAction SilentlyContinue
$conn = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:{port};")
$conn.Open()
$dbName = $conn.Database
Write-Output ("Target Database: " + $dbName)

$tmslObj = [ordered]@{{
    "createOrReplace" = [ordered]@{{
        "object" = [ordered]@{{
            "database" = $dbName
        }}
        "database" = [ordered]@{{
            "name" = $dbName
            "compatibilityLevel" = 1606
            "model" = [ordered]@{{
                "culture" = "en-US"
                "defaultPowerBIDataSourceVersion" = "powerBI_V3"
                "tables" = @()
                "relationships" = @()
            }}
        }}
    }}
}}

$bimJson = Get-Content -Raw -Encoding UTF8 "{str(BIM_PATH).replace('\\', '\\\\')}" | ConvertFrom-Json
$tmslObj.createOrReplace.database.model.tables = $bimJson.model.tables
$tmslObj.createOrReplace.database.model.relationships = $bimJson.model.relationships

$tmslText = $tmslObj | ConvertTo-Json -Depth 20

$cmd = $conn.CreateCommand()
$cmd.CommandText = $tmslText
try {{
    $res = $cmd.Execute()
    Write-Output "DEPLOY_SUCCESS"
}} catch {{
    Write-Output ("DEPLOY_ERROR: " + $_.Exception.Message)
}}
$conn.Close()
"""
    deploy_ps1.write_text(ps_script, encoding="utf-8")
    
    p = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(deploy_ps1)], capture_output=True, text=True)
    print("STDOUT:", p.stdout)
    if p.stderr:
        print("STDERR:", p.stderr)

if __name__ == "__main__":
    deploy()
