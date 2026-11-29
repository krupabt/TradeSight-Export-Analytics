import json
import re
from pathlib import Path

POWERBI_DIR = Path(r"D:\TradeSight-Export-Analytics\powerbi")
BIM_PATH = POWERBI_DIR / "TradeSight_Analytics.Dataset" / "model.bim"
DAX_FILE = POWERBI_DIR / "dax" / "TradeSight_DAX_Measures.dax"
PQ_DIR = POWERBI_DIR / "power_query"

def get_m_partition_expression(table_name: str) -> list[str]:
    m_file = PQ_DIR / f"{table_name}.m"
    if not m_file.exists():
        raise FileNotFoundError(f"Missing M script: {m_file}")
    
    content = m_file.read_text(encoding="utf-8").strip()
    # Normalize File.Contents to try both relative and absolute paths
    # e.g., Csv.Document(File.Contents("data/Fact_Orders.csv"), ...)
    lines = content.splitlines()
    cleaned_lines = []
    for line in lines:
        if line.startswith("//"):
            continue
        # Check if line contains File.Contents("data/...
        if 'File.Contents("data/' in line:
            # Replace with try Csv.Document(File.Contents("data/...")) otherwise Csv.Document(File.Contents("D:/TradeSight-Export-Analytics/powerbi/data/..."))
            line = line.replace(
                f'File.Contents("data/{table_name}.csv")',
                f'File.Contents("D:/TradeSight-Export-Analytics/powerbi/data/{table_name}.csv")'
            )
        cleaned_lines.append(line)
    return cleaned_lines

def parse_all_dax_measures() -> dict[str, str]:
    content = DAX_FILE.read_text(encoding="utf-8")
    measures = {}
    current_name = None
    current_expr = []
    
    for line in content.splitlines():
        if line.startswith("//") or not line.strip():
            continue
        m = re.match(r"^([A-Za-z0-9\s%\-_()]+)\s*=\s*$", line.strip())
        if m:
            if current_name and current_expr:
                measures[current_name] = "\n".join(current_expr).strip()
            current_name = m.group(1).strip()
            current_expr = []
        elif current_name:
            current_expr.append(line)
            
    if current_name and current_expr:
        measures[current_name] = "\n".join(current_expr).strip()
        
    return measures

def update_model_bim():
    data = json.loads(BIM_PATH.read_text(encoding="utf-8"))
    
    # 1. Update compatibilityLevel to 1606
    data["compatibilityLevel"] = 1606
    data["model"]["defaultPowerBIDataSourceVersion"] = "powerBI_V3"
    
    all_dax = parse_all_dax_measures()
    print(f"Parsed {len(all_dax)} measures from DAX file.")
    
    # Measure table mapping
    product_measures = {
        "Total Catalogue SKUs", "Average Product MRP", "Average Product COGS",
        "Catalogue Gross Margin %", "Catalogue Average Cost Markup %",
        "Total Warehouse Stock Units", "Total Stock Value (COGS)", "Total Stock Value (MRP)"
    }
    customer_measures = {
        "Total Customer Profiles", "Churned Customer Count", "Customer Churn Rate %"
    }
    
    table_dict = {t["name"]: t for t in data["model"]["tables"]}
    
    for tname, t in table_dict.items():
        # Set partition
        m_expr = get_m_partition_expression(tname)
        t["partitions"] = [
            {
                "name": tname,
                "mode": "import",
                "source": {
                    "type": "m",
                    "expression": m_expr
                }
            }
        ]
        
        # Existing measures
        existing_measures = {m["name"]: m for m in t.get("measures", [])}
        
        # Determine which measures belong here
        target_measures = []
        if tname == "Dim_Products":
            target_measures = product_measures
        elif tname == "Dim_Customers":
            target_measures = customer_measures
        elif tname == "Fact_Orders":
            target_measures = set(all_dax.keys()) - product_measures - customer_measures
            
        for mname in sorted(target_measures):
            if mname in all_dax:
                expr = all_dax[mname]
                fmt = "#,##0.00"
                if "%" in mname or "Rate" in mname:
                    fmt = "0.00%"
                elif "Revenue" in mname or "AOV" in mname or "Value" in mname:
                    if "(Cr)" in mname or "(Lakhs)" in mname:
                        fmt = "#,##0.00"
                    else:
                        fmt = "\u20b9#,##0.00"
                elif "Count" in mname or "Orders" in mname or "Units" in mname or "SKUs" in mname:
                    fmt = "#,##0"
                
                # Keep existing format string if already present
                if mname in existing_measures and "formatString" in existing_measures[mname]:
                    fmt = existing_measures[mname]["formatString"]
                    
                existing_measures[mname] = {
                    "name": mname,
                    "expression": expr,
                    "formatString": fmt
                }
                
        t["measures"] = list(existing_measures.values())
        print(f"Table {tname}: {len(t.get('columns', []))} columns, {len(t.get('measures', []))} measures, 1 partition")
        
    BIM_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Successfully updated {BIM_PATH}")

if __name__ == "__main__":
    update_model_bim()
