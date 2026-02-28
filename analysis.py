import yfinance as yf
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors

# Pull GME price data
print("Pulling GME data...")
gme = yf.download("GME", start="2020-10-01", end="2021-04-01")

# Create the price chart
print("Creating chart...")
close_prices = gme['Close'].squeeze()
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(gme.index, close_prices, color='#00b300', linewidth=2)
ax.fill_between(gme.index, close_prices, alpha=0.1, color='#00b300')
ax.set_title('GameStop (GME) Stock Price: Oct 2020 - Apr 2021', fontsize=14, fontweight='bold')
ax.set_xlabel('Date')
ax.set_ylabel('Price (USD)')
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('gme_chart.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart saved.")

# Build the PDF report
print("Building PDF...")
doc = SimpleDocTemplate("GameStop_Analysis.pdf", pagesize=letter,
                        rightMargin=inch, leftMargin=inch,
                        topMargin=inch, bottomMargin=inch)

styles = getSampleStyleSheet()
title_style = ParagraphStyle('Title', parent=styles['Title'], fontSize=24, textColor=colors.HexColor('#1a1a2e'), spaceAfter=6)
subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=12, textColor=colors.HexColor('#444444'), spaceAfter=20, alignment=TA_CENTER)
heading_style = ParagraphStyle('Heading', parent=styles['Heading2'], fontSize=14, textColor=colors.HexColor('#1a1a2e'), spaceBefore=16, spaceAfter=6)
body_style = ParagraphStyle('Body', parent=styles['Normal'], fontSize=11, leading=16, spaceAfter=10)

content = []

content.append(Paragraph("The GameStop Short Squeeze", title_style))
content.append(Paragraph("A Financial Case Study | January 2021", subtitle_style))
content.append(Spacer(1, 0.2*inch))

content.append(Image('gme_chart.png', width=6*inch, height=3*inch))
content.append(Spacer(1, 0.2*inch))

content.append(Paragraph("Background", heading_style))
content.append(Paragraph(
    "GameStop (GME) is a brick-and-mortar video game retailer that had been struggling for years as gaming moved online. "
    "By mid-2020, the stock was trading around $4 per share and hedge funds had taken massive short positions betting the company would continue to decline. "
    "Short interest reached over 140% of the available float — meaning more shares were being shorted than actually existed, a rare and dangerous situation for short sellers.", body_style))

content.append(Paragraph("What Is a Short Squeeze?", heading_style))
content.append(Paragraph(
    "Short selling involves borrowing shares and selling them, hoping to buy them back later at a lower price. "
    "A short squeeze occurs when a heavily shorted stock starts rising in price, forcing short sellers to buy shares to cover their losses — which pushes the price even higher, triggering more forced buying. "
    "It becomes a feedback loop that can cause explosive price increases in a very short time.", body_style))

content.append(Paragraph("The Catalyst", heading_style))
content.append(Paragraph(
    "In late 2020, Ryan Cohen — founder of Chewy.com — began buying large stakes in GameStop, signaling potential for a turnaround. "
    "Meanwhile, users on the Reddit forum r/WallStreetBets identified the extreme short interest and began aggressively buying shares and call options. "
    "As the price rose, short sellers were forced to cover, accelerating the squeeze.", body_style))

content.append(Paragraph("The Numbers", heading_style))
content.append(Paragraph(
    "GME stock rose from around $20 in early January 2021 to an intraday high of $483 on January 28 — a gain of over 2,000% in under four weeks. "
    "Melvin Capital, one of the primary short sellers, lost approximately $6.8 billion and required a $2.75 billion emergency bailout from other hedge funds. "
    "Trading platforms including Robinhood controversially restricted buying of GME on January 28, citing collateral requirements, which caused the price to crash back down.", body_style))

content.append(Paragraph("Key Takeaways", heading_style))
content.append(Paragraph(
    "1. Short interest above 100% of float is extremely risky for short sellers and can signal squeeze potential.<br/>"
    "2. Retail investors, when coordinated, can move markets in ways previously only possible for institutions.<br/>"
    "3. Options markets amplify price movements — the gamma squeeze from call options accelerated the price spike.<br/>"
    "4. Market structure matters — the Robinhood trading halt raised serious questions about payment for order flow and broker obligations to retail investors.", body_style))

content.append(Paragraph("Conclusion", heading_style))
content.append(Paragraph(
    "The GameStop short squeeze was a historic event that exposed structural vulnerabilities in how markets handle extreme short interest. "
    "It demonstrated that retail investors have real market power when coordinated, and sparked ongoing debates about market fairness, broker transparency, and the role of social media in finance.", body_style))

doc.build(content)
print("Done! Report saved as GameStop_Analysis.pdf")