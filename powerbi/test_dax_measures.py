import subprocess
from pathlib import Path

POWERBI_DIR = Path(r"D:\TradeSight-Export-Analytics\powerbi")

def test_measures():
    port = 51987
    ps_code = f"""
Add-Type -Path "C:\\Program Files\\WindowsApps\\Microsoft.MicrosoftPowerBIDesktop_2.160.1151.0_x64__8wekyb3d8bbwe\\bin\\Microsoft.PowerBI.AdomdClient.dll" -ErrorAction SilentlyContinue
$conn = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:{port};")
$conn.Open()

$daxQuery = @"
EVALUATE
ROW(
    "Total_Revenue_INR", [Total Export Revenue],
    "Total_Revenue_Cr", [Total Revenue (Cr)],
    "Total_Orders", [Total Orders],
    "AOV_INR", [Average Order Value (AOV)],
    "AOV_Lakhs", [AOV (Lakhs)],
    "Total_Units_Shipped", [Total Units Shipped],
    "On_Time_Deliveries", [On-Time Deliveries],
    "On_Time_Delivery_Pct", [On-Time Delivery %],
    "Delayed_Shipments", [Delayed Shipments],
    "Delayed_Shipment_Pct", [Delayed Shipment %],
    "Total_Units_Returned", [Total Units Returned],
    "Unit_Return_Rate_Pct", [Unit Return Rate %],
    "Unique_Active_Buyers", [Unique Active Buyers],
    "Repeat_Buyer_Orders", [Repeat Buyer Orders],
    "Repeat_Buyer_Rate_Pct", [Repeat Buyer Order Rate %],
    "Total_Catalogue_SKUs", [Total Catalogue SKUs],
    "Catalogue_Gross_Margin_Pct", [Catalogue Gross Margin %],
    "Average_Product_MRP", [Average Product MRP],
    "Average_Product_COGS", [Average Product COGS],
    "Total_Customer_Profiles", [Total Customer Profiles],
    "Churned_Customers", [Churned Customer Count],
    "Customer_Churn_Rate_Pct", [Customer Churn Rate %]
)
"@

$cmd = $conn.CreateCommand()
$cmd.CommandText = $daxQuery
$reader = $cmd.ExecuteReader()
while ($reader.Read()) {{
    for ($i = 0; $i -lt $reader.FieldCount; $i++) {{
        Write-Output ($reader.GetName($i) + ": " + $reader.GetValue($i))
    }}
}}
$reader.Close()
$conn.Close()
"""
    ps_file = POWERBI_DIR / "query_dax.ps1"
    ps_file.write_text(ps_code, encoding="utf-8")
    p = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", str(ps_file)], capture_output=True, text=True)
    print("STDOUT:")
    print(p.stdout)
    if p.stderr:
        print("STDERR:", p.stderr)

if __name__ == "__main__":
    test_measures()
