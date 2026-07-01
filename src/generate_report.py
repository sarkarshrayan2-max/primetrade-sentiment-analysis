from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    Table,
    TableStyle,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIGURES_DIR = PROJECT_ROOT / "outputs" / "figures"
REPORTS_DIR = PROJECT_ROOT / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = REPORTS_DIR / "primetrade_sentiment_report.pdf"


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawRightString(
        A4[0] - 40,
        25,
        f"PrimeTrade.ai Analysis Report | Page {doc.page}",
    )
    canvas.restoreState()


def chart_image(filename, max_width=7.1 * inch, max_height=5.3 * inch):
    image_path = FIGURES_DIR / filename

    if not image_path.exists():
        raise FileNotFoundError(f"Chart not found: {image_path}")

    width, height = ImageReader(str(image_path)).getSize()

    scale = min(max_width / width, max_height / height)

    return Image(
        str(image_path),
        width=width * scale,
        height=height * scale,
    )


styles = getSampleStyleSheet()

styles.add(
    ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=28,
        alignment=TA_CENTER,
        spaceAfter=14,
    )
)

styles.add(
    ParagraphStyle(
        name="Subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=11,
        leading=15,
        alignment=TA_CENTER,
        textColor=colors.grey,
        spaceAfter=24,
    )
)

styles.add(
    ParagraphStyle(
        name="SectionHeading",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=20,
        textColor=colors.HexColor("#1F4E79"),
        spaceBefore=10,
        spaceAfter=8,
    )
)

styles.add(
    ParagraphStyle(
        name="BodyTextCustom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=15,
        alignment=TA_LEFT,
        spaceAfter=8,
    )
)

styles.add(
    ParagraphStyle(
        name="FigureCaption",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#555555"),
        spaceBefore=5,
        spaceAfter=12,
    )
)

story = []

# Title page
story.append(Spacer(1, 1.1 * inch))
story.append(
    Paragraph(
        "Bitcoin Market Sentiment and Hyperliquid Trader Performance",
        styles["ReportTitle"],
    )
)
story.append(
    Paragraph(
        "Exploratory analysis of trader profitability, behaviour, and sentiment regimes",
        styles["Subtitle"],
    )
)

story.append(
    Paragraph(
        "<b>Dataset scope:</b> 211,224 Hyperliquid trade records, 32 accounts, "
        "and daily Bitcoin Fear & Greed Index classifications.",
        styles["BodyTextCustom"],
    )
)

story.append(Spacer(1, 0.2 * inch))

summary_data = [
    ["Key result", "Value"],
    ["Highest median daily PnL efficiency", "Extreme Greed: $7,500 per $1M volume"],
    ["Most profitable active-day consistency", "Extreme Greed: 87.7%"],
    ["Statistically significant comparisons", "Extreme Greed > Greed and Neutral"],
    ["Top-5 trader PnL concentration", "65.8% to 80.5% across regimes"],
]

summary_table = Table(summary_data, colWidths=[2.7 * inch, 4.0 * inch])
summary_table.setStyle(
    TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("LEADING", (0, 0), (-1, -1), 12),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D9E2F3")),
            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F7FAFC")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]
    )
)
story.append(summary_table)
story.append(PageBreak())

# Methodology
story.append(Paragraph("1. Data and Methodology", styles["SectionHeading"]))
story.append(
    Paragraph(
        "The Hyperliquid trader dataset was joined with the Bitcoin Fear & Greed "
        "Index using the calendar date extracted from <b>Timestamp IST</b>. "
        "Profitability metrics use rows where <b>Closed PnL != 0</b>. "
        "Raw Buy and Sell rows were not assumed to represent long or short "
        "positions; only explicit Open Long, Open Short, Close Long, and Close "
        "Short rows were used for directional analysis.",
        styles["BodyTextCustom"],
    )
)
story.append(
    Paragraph(
        "Daily PnL efficiency is calculated as daily realised PnL divided by "
        "daily traded volume, scaled to $1M volume. It is an efficiency proxy, "
        "not ROI, because account capital and reliable leverage data were not available.",
        styles["BodyTextCustom"],
    )
)
story.append(
    Paragraph(
        "Because realised PnL was heavily skewed, non-parametric tests were used: "
        "Kruskal-Wallis for overall differences and Mann-Whitney U tests with Holm "
        "correction for pairwise comparisons.",
        styles["BodyTextCustom"],
    )
)

story.append(Paragraph("2. Main Result: PnL Efficiency", styles["SectionHeading"]))
story.append(chart_image("median_daily_pnl_efficiency_by_sentiment.png"))
story.append(
    Paragraph(
        "Figure 1. Extreme Greed had the highest typical daily realised-PnL efficiency "
        "at approximately $7,500 per $1M traded. The overall difference across "
        "sentiment regimes was statistically significant (Kruskal-Wallis H = 17.10, p = 0.0018).",
        styles["FigureCaption"],
    )
)

story.append(
    Paragraph(
        "Holm-adjusted pairwise tests found Extreme Greed significantly higher than "
        "Greed (p = 0.0008) and Neutral (p = 0.0342). Its difference from Fear was "
        "not statistically significant after multiple-comparison correction.",
        styles["BodyTextCustom"],
    )
)
story.append(PageBreak())

# Consistency
story.append(Paragraph("3. Profitability Consistency", styles["SectionHeading"]))
story.append(chart_image("profitable_day_rate_by_sentiment.png"))
story.append(
    Paragraph(
        "Figure 2. Extreme Greed had profitable realised PnL on 87.7% of active "
        "trading days, the highest consistency among all sentiment regimes.",
        styles["FigureCaption"],
    )
)

story.append(
    Paragraph(
        "Extreme Fear had only 14 active trading days, so its results should be "
        "interpreted cautiously despite high average PnL values.",
        styles["BodyTextCustom"],
    )
)

story.append(Paragraph("4. Trade Size and Positioning", styles["SectionHeading"]))
story.append(chart_image("median_trade_size_by_sentiment.png"))
story.append(
    Paragraph(
        "Figure 3. Typical trade sizes were larger during Fear and Extreme Fear. "
        "This measures order-size exposure rather than leverage.",
        styles["FigureCaption"],
    )
)

story.append(chart_image("long_trade_share_by_sentiment.png"))
story.append(
    Paragraph(
        "Figure 4. Clear long openings were more common during Fear and Extreme Fear, "
        "while Greed and Extreme Greed showed relatively more short-oriented positioning.",
        styles["FigureCaption"],
    )
)
story.append(PageBreak())

# Long vs short / concentration
story.append(Paragraph("5. Long vs Short Outcomes", styles["SectionHeading"]))
story.append(chart_image("long_short_win_rate_by_sentiment.png"))
story.append(
    Paragraph(
        "Figure 5. Closed long positions had higher win rates than closed short "
        "positions in every sentiment regime. This compares sentiment on the "
        "closing date of the position.",
        styles["FigureCaption"],
    )
)
story.append(PageBreak())
story.append(Paragraph("6. Trader Concentration", styles["SectionHeading"]))
story.append(chart_image("top5_pnl_concentration_by_sentiment.png"))
story.append(
    Paragraph(
        "Figure 6. Positive PnL was concentrated among a small group of accounts. "
        "The top five accounts generated 65.8% to 80.5% of positive account-level PnL.",
        styles["FigureCaption"],
    )
)

story.append(
    Paragraph(
        "A robustness check removed the five highest-PnL accounts globally. "
        "Extreme Greed still had the highest PnL efficiency at approximately "
        "$12,924 per $1M volume, showing that the finding was not solely driven "
        "by those accounts.",
        styles["BodyTextCustom"],
    )
)
story.append(PageBreak())

# Implications & limitations
story.append(Paragraph("7. Strategy Implications", styles["SectionHeading"]))
implications = [
    "Use sentiment as a market-regime feature rather than a standalone buy or sell signal.",
    "Extreme Greed was associated with the highest realised-PnL efficiency in this sample, but risk limits remain necessary.",
    "Monitor order-size exposure during Fear and Extreme Fear because typical trade size was higher.",
    "Evaluate short-side strategies carefully because long closures had higher win rates in every sentiment regime.",
    "Track account-level metrics separately because aggregate outcomes are influenced by a small group of traders.",
]

for item in implications:
    story.append(Paragraph(f"- {item}", styles["BodyTextCustom"]))

story.append(Paragraph("8. Limitations", styles["SectionHeading"]))
limitations = [
    "The dataset covers 32 Hyperliquid accounts and may not represent all traders.",
    "The analysis identifies association, not causation.",
    "Sentiment was matched to the date of the recorded trade event.",
    "Extreme Fear has a small sample of 14 active trading days.",
    "Reliable leverage and account-capital data were unavailable.",
    "Closed PnL was not adjusted for fees because the dataset documentation did not confirm whether fees were already included.",
]

for item in limitations:
    story.append(Paragraph(f"- {item}", styles["BodyTextCustom"]))

story.append(Paragraph("9. Conclusion", styles["SectionHeading"]))
story.append(
    Paragraph(
        "Within this Hyperliquid sample, Extreme Greed was associated with the highest "
        "and most statistically supported realised-PnL efficiency. The relationship "
        "persisted after removing the five highest-PnL accounts, although positive "
        "PnL remained concentrated among a small number of traders.",
        styles["BodyTextCustom"],
    )
)

document = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=40,
    leftMargin=40,
    topMargin=40,
    bottomMargin=40,
)

document.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)

print(f"PDF created successfully: {OUTPUT_FILE}")