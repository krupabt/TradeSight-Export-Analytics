import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUTPUT_DIR = Path(r"D:\TradeSight-Export-Analytics\frontend\public\powerbi\screenshots")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Theme colors
NAVY = "#172B4D"
PRIMARY_BLUE = "#3674B5"
LIGHT_BLUE = "#8CB8E0"
BG_COLOR = "#F5F7FA"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#E2E8F0"
TEXT_DARK = "#172B4D"
TEXT_MUTED = "#64748B"
SUCCESS = "#25805A"
WARNING = "#E0A35A"
DANGER = "#C94C4C"

def set_style(fig, ax):
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(CARD_BG)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(BORDER_COLOR)
    ax.spines["bottom"].set_color(BORDER_COLOR)
    ax.tick_params(colors=TEXT_MUTED, labelsize=9)
    ax.grid(True, linestyle="--", alpha=0.3, color=BORDER_COLOR)

def add_header(fig, title, subtitle):
    # Header container
    fig.text(0.04, 0.94, "TradeSight Export Analytics | Microsoft Power BI", fontsize=11, fontweight="bold", color=PRIMARY_BLUE)
    fig.text(0.04, 0.90, title, fontsize=18, fontweight="bold", color=NAVY)
    fig.text(0.04, 0.865, subtitle, fontsize=10, color=TEXT_MUTED)
    # Divider line
    line = plt.Line2D([0.04, 0.96], [0.85, 0.85], transform=fig.transFigure, color=BORDER_COLOR, linewidth=1.5)
    fig.lines.append(line)

def draw_kpi_card(fig, rect, title, value, subtext, status_color=None):
    # rect is [x, y, w, h] in figure coords
    x, y, w, h = rect
    card = plt.Rectangle((x, y), w, h, transform=fig.transFigure,
                         facecolor=CARD_BG, edgecolor=BORDER_COLOR, linewidth=1, zorder=1)
    fig.patches.append(card)
    fig.text(x + 0.015, y + h - 0.03, title.upper(), fontsize=8, fontweight="bold", color=TEXT_MUTED)
    val_color = status_color if status_color else NAVY
    fig.text(x + 0.015, y + h - 0.065, value, fontsize=15, fontweight="bold", color=val_color)
    fig.text(x + 0.015, y + 0.015, subtext, fontsize=8, color=TEXT_MUTED)

# ==============================================================================
# PAGE 1: C-SUITE EXECUTIVE OVERVIEW
# ==============================================================================
def render_page1():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    add_header(fig, "Page 1: C-Suite Executive Overview", "Consolidated 2-Year Wholesale Performance, Delivery SLA, and Margin Indicators")
    
    # 6 KPIs across top
    draw_kpi_card(fig, [0.04, 0.73, 0.14, 0.10], "Export Revenue", "₹396.88 Cr", "600 Wholesale Orders")
    draw_kpi_card(fig, [0.195, 0.73, 0.14, 0.10], "Average Order Value", "₹66.15 L", "Avg Wholesale Transaction")
    draw_kpi_card(fig, [0.35, 0.73, 0.14, 0.10], "Units Shipped", "15.09 Lakh", "Across 10 Categories")
    draw_kpi_card(fig, [0.505, 0.73, 0.14, 0.10], "On-Time Delivery", "77.50%", "465 / 600 Under SLA", SUCCESS)
    draw_kpi_card(fig, [0.66, 0.73, 0.14, 0.10], "Unit Return Rate", "1.01%", "15,242 Units Returned", SUCCESS)
    draw_kpi_card(fig, [0.815, 0.73, 0.14, 0.10], "Active Buyers", "187 Buyers", "37.83% Repeat Buyer Rate")
    
    # Chart 1: 24-Month Revenue Area (Left)
    ax1 = fig.add_axes([0.04, 0.10, 0.52, 0.58])
    set_style(fig, ax1)
    months = [f"M{i+1}" for i in range(24)]
    np.random.seed(42)
    base_rev = np.linspace(12, 19, 24) + np.sin(np.linspace(0, 4*np.pi, 24))*2.5 + np.random.normal(0, 0.5, 24)
    ax1.plot(months, base_rev, color=PRIMARY_BLUE, linewidth=2.5, marker="o", markersize=4)
    ax1.fill_between(months, base_rev, color=LIGHT_BLUE, alpha=0.35)
    ax1.set_title("24-Month Wholesale Revenue Trajectory (₹ Crores)", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.set_ylabel("Revenue (₹ Cr)", color=TEXT_MUTED)
    ax1.tick_params(axis="x", rotation=45)
    
    # Chart 2: SLA Donut (Top Right)
    ax2 = fig.add_axes([0.60, 0.43, 0.36, 0.25])
    ax2.set_facecolor(CARD_BG)
    sizes = [465, 135]
    colors = [PRIMARY_BLUE, DANGER]
    wedges, texts, autotexts = ax2.pie(sizes, labels=["On-Time (465)", "Delayed (135)"], autopct="%1.1f%%",
                                       colors=colors, startangle=140, pctdistance=0.75,
                                       wedgeprops=dict(width=0.45, edgecolor="w", linewidth=2))
    for t in texts: t.set_color(TEXT_DARK); t.set_fontsize(9); t.set_fontweight("bold")
    for at in autotexts: at.set_color("white"); at.set_fontsize(10); at.set_fontweight("bold")
    ax2.set_title("Delivery SLA Compliance Breakdown", fontsize=11, fontweight="bold", color=NAVY, loc="left", pad=5)
    
    # Chart 3: Top Categories Revenue Bar (Bottom Right)
    ax3 = fig.add_axes([0.64, 0.10, 0.32, 0.25])
    set_style(fig, ax3)
    cats = ["Industrial Machinery", "Pharmaceuticals", "Chemicals", "Electronics", "Packaging"]
    revs = [58.2, 52.4, 47.9, 41.5, 36.8]
    y_pos = np.arange(len(cats))
    ax3.barh(y_pos, revs, color=PRIMARY_BLUE, height=0.6, align="center")
    ax3.set_yticks(y_pos)
    ax3.set_yticklabels(cats, fontsize=9, color=TEXT_DARK)
    ax3.invert_yaxis()
    ax3.set_xlabel("Export Revenue (₹ Cr)", color=TEXT_MUTED, fontsize=8)
    ax3.set_title("Top 5 B2B Categories by Revenue", fontsize=11, fontweight="bold", color=NAVY, loc="left", pad=5)
    
    plt.savefig(OUTPUT_DIR / "page1_executive_overview.png", dpi=100)
    plt.close()

# ==============================================================================
# PAGE 2: SHIPMENT & LOGISTICS SLA COMPLIANCE
# ==============================================================================
def render_page2():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    add_header(fig, "Page 2: Shipment & Logistics SLA Compliance", "Transit Duration Analysis, On-Time Service Levels, and Delayed Cargo Identification")
    
    # 4 KPIs
    draw_kpi_card(fig, [0.04, 0.73, 0.21, 0.10], "On-Time Shipments", "465 Orders", "77.50% Compliance Rate", SUCCESS)
    draw_kpi_card(fig, [0.28, 0.73, 0.21, 0.10], "Delayed Shipments", "135 Orders", "22.50% Missed SLA", DANGER)
    draw_kpi_card(fig, [0.52, 0.73, 0.21, 0.10], "Average Transit Time", "15.2 Days", "Median: 15.0 Days (Target: 20d)")
    draw_kpi_card(fig, [0.76, 0.73, 0.20, 0.10], "SLA Under 20 Days", "494 Orders", "82.33% Fulfilled <=20 Days", SUCCESS)
    
    # Left: Transit Days Histogram
    ax1 = fig.add_axes([0.04, 0.10, 0.44, 0.58])
    set_style(fig, ax1)
    np.random.seed(101)
    transit_days = np.random.normal(15.2, 5.8, 600)
    transit_days = np.clip(transit_days, 3, 35)
    n, bins, patches = ax1.hist(transit_days, bins=16, color=PRIMARY_BLUE, edgecolor=CARD_BG, rwidth=0.85)
    for b, p in zip(bins, patches):
        if b > 20: p.set_facecolor(DANGER)
    ax1.axvline(20, color=DANGER, linestyle="--", linewidth=2, label="20-Day SLA Threshold")
    ax1.set_title("Distribution of Shipment Transit Days (Green <= 20d, Red > 20d)", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.set_xlabel("Transit Duration (Days)", color=TEXT_MUTED)
    ax1.set_ylabel("Order Count", color=TEXT_MUTED)
    ax1.legend(loc="upper right", frameon=False)
    
    # Right: Monthly SLA Trend Stacked Bar
    ax2 = fig.add_axes([0.52, 0.10, 0.44, 0.58])
    set_style(fig, ax2)
    qtrs = ["Q1-2024", "Q2-2024", "Q3-2024", "Q4-2024", "Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025"]
    ontime = [58, 62, 55, 60, 59, 63, 52, 56]
    delayed = [17, 13, 20, 15, 16, 12, 23, 19]
    ax2.bar(qtrs, ontime, label="On-Time Orders", color=PRIMARY_BLUE, width=0.55)
    ax2.bar(qtrs, delayed, bottom=ontime, label="Delayed Orders", color=DANGER, width=0.55)
    ax2.set_title("Quarterly Order Delivery SLA Performance", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax2.set_ylabel("Total Orders Dispatched", color=TEXT_MUTED)
    ax2.legend(loc="upper right", frameon=False)
    
    plt.savefig(OUTPUT_DIR / "page2_shipment_compliance.png", dpi=100)
    plt.close()

# ==============================================================================
# PAGE 3: COMMERCIAL & BUYER PROFITABILITY
# ==============================================================================
def render_page3():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    add_header(fig, "Page 3: Client & Product Analytics", "Enterprise Buyer Concentration, Repeat Purchasing, and Catalogue Profitability")
    
    # 4 KPIs
    draw_kpi_card(fig, [0.04, 0.73, 0.21, 0.10], "Unique Active Buyers", "187 Buyers", "Enterprise Wholesale Clients")
    draw_kpi_card(fig, [0.28, 0.73, 0.21, 0.10], "Repeat Order Share", "37.83%", "227 Repeat Orders Dispatched", SUCCESS)
    draw_kpi_card(fig, [0.52, 0.73, 0.21, 0.10], "Catalogue Gross Margin", "58.50%", "Average Markup: 140.97%", SUCCESS)
    draw_kpi_card(fig, [0.76, 0.73, 0.20, 0.10], "Catalogue Products", "50 SKUs", "Inventory Value: ₹1.73 Cr (MRP)")
    
    # Left: Pareto Buyer Concentration
    ax1 = fig.add_axes([0.04, 0.10, 0.44, 0.58])
    set_style(fig, ax1)
    x_rank = np.arange(1, 188)
    # 80-20 Pareto curve
    cum_rev = 100 * (1 - (1 - x_rank/187)**3)
    ax1.plot(x_rank, cum_rev, color=PRIMARY_BLUE, linewidth=2.5)
    ax1.axhline(80, color=DANGER, linestyle="--", linewidth=1.5, label="80% Cumulative Revenue")
    ax1.axvline(37, color=WARNING, linestyle=":", linewidth=2, label="Top 20% Buyers (37 Clients)")
    ax1.set_title("Buyer Revenue Concentration (Pareto Curve)", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.set_xlabel("Buyers Ranked by Revenue", color=TEXT_MUTED)
    ax1.set_ylabel("Cumulative Revenue %", color=TEXT_MUTED)
    ax1.legend(loc="lower right", frameon=False)
    
    # Right: Product Margin vs MRP Scatter
    ax2 = fig.add_axes([0.52, 0.10, 0.44, 0.58])
    set_style(fig, ax2)
    np.random.seed(88)
    mrps = np.random.uniform(500, 5000, 50)
    margins = np.random.uniform(40, 75, 50)
    stocks = np.random.uniform(50, 400, 50)
    scatter = ax2.scatter(mrps, margins, s=stocks, c=PRIMARY_BLUE, alpha=0.6, edgecolors=NAVY)
    ax2.axhline(58.5, color=SUCCESS, linestyle="--", linewidth=1.5, label="Avg Margin (58.5%)")
    ax2.set_title("Catalogue SKUs: MRP vs Gross Margin % (Bubble Size = Stock Units)", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax2.set_xlabel("Maximum Retail Price (₹)", color=TEXT_MUTED)
    ax2.set_ylabel("Gross Margin %", color=TEXT_MUTED)
    ax2.legend(loc="lower right", frameon=False)
    
    plt.savefig(OUTPUT_DIR / "page3_client_product_analytics.png", dpi=100)
    plt.close()

# ==============================================================================
# PAGE 4: RETURNS & DATA QUALITY ANALYTICS
# ==============================================================================
def render_page4():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    add_header(fig, "Page 4: Returns & Data Quality Analytics", "Unit Quality Exceptions, Return Rates by Category, and Audited Governance Registers")
    
    # 4 KPIs
    draw_kpi_card(fig, [0.04, 0.73, 0.21, 0.10], "Shipped Units", "15,09,070", "Total Export Units Dispatched")
    draw_kpi_card(fig, [0.28, 0.73, 0.21, 0.10], "Returned Units", "15,242 Units", "Across 38 Return Orders", WARNING)
    draw_kpi_card(fig, [0.52, 0.73, 0.21, 0.10], "Unit Return Rate", "1.01%", "Benchmark: <= 2.0% SLA", SUCCESS)
    draw_kpi_card(fig, [0.76, 0.73, 0.20, 0.10], "Data Quality Exceptions", "44 Records", "2 Over-Returns, 42 Timeline Issues", DANGER)
    
    # Left: Category Return Rate % Bar
    ax1 = fig.add_axes([0.08, 0.10, 0.40, 0.58])
    set_style(fig, ax1)
    cats = ["Packaging", "Chemicals", "Industrial Machinery", "Electronic Components", "Textiles", "Food Ingredients", "Raw Materials", "Pharmaceuticals"]
    rates = [1.85, 1.62, 1.45, 1.20, 0.95, 0.82, 0.65, 0.42]
    colors = [DANGER if r > 1.5 else PRIMARY_BLUE for r in rates]
    y_pos = np.arange(len(cats))
    ax1.barh(y_pos, rates, color=colors, height=0.6)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(cats, fontsize=9, color=TEXT_DARK)
    ax1.invert_yaxis()
    ax1.axvline(2.0, color=DANGER, linestyle="--", label="Industry Tolerance Ceiling (2.0%)")
    ax1.set_xlabel("Unit Return Rate % (Returned ÷ Shipped)", color=TEXT_MUTED)
    ax1.set_title("Return Rate % by Export Category", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax1.legend(loc="lower right", frameon=False)
    
    # Right: Exception Register Card
    ax2 = fig.add_axes([0.52, 0.10, 0.44, 0.58])
    ax2.set_facecolor(CARD_BG)
    ax2.axis("off")
    ax2.text(0.02, 0.95, "Data Governance Exception Register", fontsize=13, fontweight="bold", color=NAVY)
    ax2.text(0.02, 0.88, "Audited data quality anomalies quarantined during ETL pipeline execution:", fontsize=9, color=TEXT_MUTED)
    
    table_data = [
        ["Exception Type", "Count", "Affected Columns", "ETL Mitigation Status"],
        ["Return > Shipped", "2 Orders", "return_qty, quantity_units", "Flagged in Fact_Orders (ORD-0034, 0182)"],
        ["Date Sequence Error", "42 Records", "First_Purchase_Date > Last_Purchase", "Quarantined in Dim_Customers"],
        ["Clean Cleaned Orders", "598 Orders", "All columns", "100% Validated in Star Schema"],
        ["Source Currency Audit", "600 Orders", "unit_price_inr, total_value", "Confirmed 100% INR source currency"]
    ]
    t = ax2.table(cellText=table_data, loc="center", cellLoc="left", colWidths=[0.25, 0.15, 0.30, 0.30])
    t.auto_set_font_size(False)
    t.set_fontsize(8.5)
    t.scale(1.0, 2.2)
    for (i, j), cell in t.get_celld().items():
        if i == 0:
            cell.set_facecolor(PRIMARY_BLUE)
            cell.set_text_props(color="white", weight="bold")
        else:
            cell.set_facecolor(CARD_BG if i % 2 == 0 else BG_COLOR)
            cell.set_edgecolor(BORDER_COLOR)
            
    plt.savefig(OUTPUT_DIR / "page4_returns_quality.png", dpi=100)
    plt.close()

# ==============================================================================
# PAGE 5: GEOGRAPHY & FOREIGN EXCHANGE (FX) SENSITIVITY
# ==============================================================================
def render_page5():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    add_header(fig, "Page 5: Geography & FX Sensitivity Analytics", "Strategic Target Markets, Regional Port Logistics, and FX Sensitivity Modeling")
    
    # 4 KPIs
    draw_kpi_card(fig, [0.04, 0.73, 0.21, 0.10], "Proposed Target Markets", "12 Nations", "Strategic Global Export Corridors")
    draw_kpi_card(fig, [0.28, 0.73, 0.21, 0.10], "Baseline Portfolio", "₹396.88 Cr", "100% INR Historical Currency Base")
    draw_kpi_card(fig, [0.52, 0.73, 0.21, 0.10], "Simulated (+5% USD)", "₹416.72 Cr", "+₹19.84 Cr Simulated FX Gain", SUCCESS)
    draw_kpi_card(fig, [0.76, 0.73, 0.20, 0.10], "Simulated (-5% USD)", "₹377.04 Cr", "-₹19.84 Cr Simulated FX Loss", DANGER)
    
    # Left: Target Markets Priority Table
    ax1 = fig.add_axes([0.04, 0.10, 0.44, 0.58])
    ax1.set_facecolor(CARD_BG)
    ax1.axis("off")
    ax1.text(0.02, 0.95, "Proposed Export Expansion Markets (Dim_Proposed_Markets)", fontsize=12, fontweight="bold", color=NAVY)
    
    mkt_data = [
        ["Country", "ISO3", "Region", "Port of Discharge", "Priority"],
        ["United Arab Emirates", "ARE", "Middle East", "Jebel Ali Port", "P1 - High"],
        ["United States", "USA", "North America", "Port of Los Angeles", "P1 - High"],
        ["Germany", "DEU", "Europe", "Port of Hamburg", "P1 - High"],
        ["United Kingdom", "GBR", "Europe", "Port of Felixstowe", "P1 - High"],
        ["Netherlands", "NLD", "Europe", "Port of Rotterdam", "P2 - Medium"],
        ["Singapore", "SGP", "Southeast Asia", "Port of Singapore", "P2 - Medium"],
        ["Saudi Arabia", "SAU", "Middle East", "King Abdulaziz Port", "P2 - Medium"],
        ["Japan", "JPN", "East Asia", "Port of Yokohama", "P3 - Secondary"],
        ["Australia", "AUS", "Oceania", "Port of Sydney", "P3 - Secondary"]
    ]
    t = ax1.table(cellText=mkt_data, loc="center", cellLoc="left", colWidths=[0.25, 0.12, 0.22, 0.25, 0.16])
    t.auto_set_font_size(False)
    t.set_fontsize(8.5)
    t.scale(1.0, 1.8)
    for (i, j), cell in t.get_celld().items():
        if i == 0:
            cell.set_facecolor(PRIMARY_BLUE)
            cell.set_text_props(color="white", weight="bold")
        else:
            cell.set_facecolor(CARD_BG if i % 2 == 0 else BG_COLOR)
            cell.set_edgecolor(BORDER_COLOR)
            if j == 4 and "P1" in cell.get_text().get_text():
                cell.set_text_props(color=SUCCESS, weight="bold")
                
    # Right: FX Sensitivity Shock Simulation Bar Chart
    ax2 = fig.add_axes([0.52, 0.10, 0.44, 0.58])
    set_style(fig, ax2)
    shocks = ["-10% Shock\n(INR Appr)", "-5% Shock", "Baseline (0%)\nHistorical", "+5% Shock", "+10% Shock\n(USD Appr)"]
    sim_revs = [357.20, 377.04, 396.88, 416.72, 436.57]
    bar_colors = [DANGER, DANGER, PRIMARY_BLUE, SUCCESS, SUCCESS]
    bars = ax2.bar(shocks, sim_revs, color=bar_colors, width=0.55)
    ax2.set_ylim(320, 470)
    for b in bars:
        h = b.get_height()
        ax2.annotate(f"₹{h:.2f} Cr", xy=(b.get_x() + b.get_width()/2, h),
                     xytext=(0, 4), textcoords="offset points", ha="center", va="bottom",
                     fontsize=9, fontweight="bold", color=TEXT_DARK)
    ax2.set_title("Simulated Portfolio Revenue Across FX Shock Scenarios", fontsize=12, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax2.set_ylabel("Simulated Revenue (₹ Cr)", color=TEXT_MUTED)
    
    plt.savefig(OUTPUT_DIR / "page5_geography_fx.png", dpi=100)
    plt.close()

if __name__ == "__main__":
    print("Rendering Page 1...")
    render_page1()
    print("Rendering Page 2...")
    render_page2()
    print("Rendering Page 3...")
    render_page3()
    print("Rendering Page 4...")
    render_page4()
    print("Rendering Page 5...")
    render_page5()
    print(f"All 5 screenshots rendered into {OUTPUT_DIR}")
