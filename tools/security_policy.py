"""Little Hive House's Information Security Policy -> security-policy.pdf (served at littlehivehouse.com/security-policy.pdf).

v1.0 (17 Nov 2026) was written for the TikTok Shop review. v1.1 (6 Dec 2026) adds Amazon (the Direct-to-Consumer
Shipping request: label images, security@amazon.com within 24 hours), the password rules, test data, a named
incident lead and a review every 6 months. v1.2 (15 Dec 2026): scans before every release and twice a month, 13 months of
access records reviewed every 2 weeks, deadlines to fix; and the source repository described as it is (public code, no
secrets or customer data in it). Update EFFECTIVE the day it is published. Edit the text here and run: python3 tools/security_policy.py"""
import pathlib

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = pathlib.Path(__file__).resolve().parents[1]
FONTS = ROOT / "functions" / "fonts"
pdfmetrics.registerFont(TTFont("Jost", str(FONTS / "Jost-Medium.ttf")))
pdfmetrics.registerFont(TTFont("Serif", str(FONTS / "DMSerifDisplay-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Caps", str(FONTS / "JosefinSans-Bold.ttf")))

INK, SOFT, HONEY = HexColor("#2B2118"), HexColor("#6A5845"), HexColor("#E39B14")
VERSION, EFFECTIVE, NEXT = "1.2", "December 15, 2026", "June 2027"

title = ParagraphStyle("t", fontName="Serif", fontSize=24, leading=28, textColor=INK)
sub = ParagraphStyle("s", fontName="Jost", fontSize=8.5, leading=12, textColor=SOFT)
h = ParagraphStyle("h", fontName="Caps", fontSize=10.5, leading=14, textColor=INK, spaceBefore=12, spaceAfter=4)
body = ParagraphStyle("b", fontName="Jost", fontSize=9.5, leading=13.5, textColor=INK)
small = ParagraphStyle("sm", fontName="Jost", fontSize=8.5, leading=12, textColor=INK)
label = ParagraphStyle("l", fontName="Caps", fontSize=8, leading=11, textColor=SOFT)


def bullets(items):
    return ListFlowable([ListItem(Paragraph(t, body), leftIndent=14) for t in items],
                        bulletType="bullet", bulletColor=HONEY, start="\u2022", leftIndent=14, bulletFontSize=9,
                        bulletFontName="Helvetica", spaceBefore=1)


S = []


def sec(n, name, intro=None, items=None):
    S.append(Paragraph(f"{n}. {name.upper()}", h))
    if intro:
        S.append(Paragraph(intro, body))
        S.append(Spacer(1, 3))
    if items:
        S.append(bullets(items))


S += [Paragraph("Information Security Policy", title), Spacer(1, 4),
      Paragraph(f"Little Hive House (sole proprietorship, Georgia, USA) · littlehivehouse.com · Version {VERSION}, "
                f"effective {EFFECTIVE} · Next review: {NEXT}", sub), Spacer(1, 10)]
info = Table([
    [Paragraph("POLICY OWNER", label), Paragraph("The business owner (sole proprietor), Thiago Litzkow Vargas, who is accountable for information security", small)],
    [Paragraph("APPLIES TO", label), Paragraph("Everyone who works on the business (the two owners; there are no employees or contractors), the website "
                                               "littlehivehouse.com, the private admin app (Hive Admin), the store backend and every connected sales channel: "
                                               "TikTok Shop, Amazon and Etsy", small)],
    [Paragraph("SECURITY CONTACT", label), Paragraph("support@littlehivehouse.com · incident lead: Thiago Litzkow Vargas (thiago_litzkow@icloud.com)", small)],
], colWidths=[1.35 * inch, 5.65 * inch])
info.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                          ("LINEBELOW", (0, 0), (-1, -2), 0.4, HexColor("#E8D6B3"))]))
S.append(info)

sec(1, "Purpose", "This policy sets out how Little Hive House protects the confidentiality, integrity and availability of the "
    "information it handles: customer orders, names, shipping addresses, email addresses, photos customers upload for printing, "
    "and data received from sales channels such as TikTok Shop and Amazon (together, \"customer data\").")
sec(2, "Data we handle and why", "We collect and use only the data needed to make, ship and support an order.", [
    "TikTok Shop: order details, buyer name and shipping address, products ordered, and photos a buyer sends for a photo magnet, "
    "used only to fulfil and support that buyer's order and keep the records the law requires.",
    "Amazon: order details without buyer personal data, and, when we buy an Amazon shipping label for one of our own orders, the label "
    "image Amazon returns (it shows the buyer's name and shipping address). The label is used only to print it and ship that order.",
    "We never sell, rent or share customer data with third parties for their own purposes.",
    "We do not use channel data for advertising, for marketing outside that channel, for profiling, or to train any AI model, and we "
    "do not combine it with other data to identify or contact buyers outside the order.",
])
sec(3, "Access control", "Access to customer data follows least privilege and need to know.", [
    "Only the two owners can open Hive Admin, each with a personal account; there are no shared logins. Admin rights are a server-side "
    "flag granted only to email addresses on a fixed allow-list.",
    "Database and file-storage security rules deny all access by default. A customer can read only their own account and order status; "
    "order records, uploaded photos, shipping labels and channel data can be read only by admins, and only the server writes them.",
    "Shipping labels are shown only to a signed-in owner, for the order being shipped, through a link that expires after one hour.",
    "Passwords: every business account (Google/Firebase, GitHub, Stripe, TikTok Shop, Amazon, Etsy, email) has a unique password of at "
    "least 12 characters including letters, numbers and special characters, kept in a password manager, with two-step verification "
    "(MFA) turned on. Passwords are changed at least once a year (no password older than 365 days) and immediately if exposure is suspected.",
    "Access is removed immediately if a person stops working on the business or a device is lost.",
])
sec(4, "Protection of API credentials and tokens", None, [
    "API keys and app secrets (including TikTok Shop and Amazon LWA client secrets) are stored only as encrypted secrets in the "
    "deployment system (GitHub Actions secrets) and injected into the server at deploy time. They are never written into source "
    "code, sent by chat or email, or exposed to a browser.",
    "OAuth access and refresh tokens from sales channels are stored server-side in an admin-only database collection, used only by "
    "the store backend. All calls to channel APIs are made from the server.",
    "If a secret or token may have been exposed, it is revoked and replaced at once.",
])
sec(5, "Encryption", None, [
    "In transit: the website, admin app and backend are served only over HTTPS (TLS 1.2 or newer); all API calls to TikTok Shop, "
    "Amazon and other providers use HTTPS.",
    "At rest: customer data is stored on Google Cloud (Firebase: Cloud Firestore and Cloud Storage, region us-east1), which encrypts "
    "all stored data with AES-256; the keys are created, rotated and protected by Google's key management system.",
    "Payments are processed by Stripe; we never see or store full card numbers.",
])
sec(6, "Data retention and deletion", None, [
    "Amazon shipping label images are deleted automatically 30 days after the label is bought, and are never copied or backed up.",
    "Photos in a paid order are kept for 1 year (for reprints), then deleted automatically. Photos uploaded but never ordered are "
    "deleted after 30 days.",
    "Order data is kept only as long as needed to fulfil, support and account for the order, and for the periods required by tax and "
    "accounting law. When we stop selling on a channel or a buyer asks, their data is deleted except records the law requires us to keep.",
    "Printed documents that show personal data (packing slips, shipping labels, print sheets) are kept out of public view and "
    "destroyed when no longer needed.",
])
sec(7, "Secure development and change management", None, [
    "All code and configuration live in a GitHub repository with full change history. The code is publicly readable and holds no "
    "secrets and no customer data (GitHub secret scanning with push protection is on); only the owners can change it and deploy it.",
    "Before every release the code is scanned for vulnerabilities (CodeQL and Semgrep, covering the OWASP Top 10) and so are the "
    "third-party packages (npm audit). A release with an open critical or high finding is blocked.",
    "The same scans, plus an external scan of the live website (OWASP ZAP and our own access checks), run on the 1st and 15th of "
    "every month. Critical findings are fixed within 7 days and high ones within 30 days of discovery; the date each was first seen is kept.",
    "Every change is tested with the automated test suite before release and deployed only through the automated pipeline; any "
    "release can be rolled back to a previous version.",
    "Tests never use real customer data: they run with made-up orders, names and addresses against in-memory test databases.",
    "Security and privacy are considered before any new integration is built, and only the API permissions it needs are requested.",
    "Dependencies and the server runtime are kept on supported versions and updated when security advisories are published.",
])
sec(8, "Devices", None, [
    "Business work is done on the owners' own phones and computers, which must have a screen lock, automatic operating-system "
    "updates, the built-in firewall and malware protection turned on, and no shared user accounts.",
    "Customer data is never copied to USB drives or kept on personal devices; a shipping label is opened in the browser only to print it.",
])
sec(9, "Third-party services", "We rely on established providers with their own security programs: Google Cloud/Firebase (hosting, "
    "database, storage, sign-in), GitHub (source code and deployment), Cloudflare (domain, email routing and image delivery), Stripe "
    "(payments), Resend (order emails), USPS and Shippo (shipping labels and tracking), and the sales channels themselves (TikTok "
    "Shop, Amazon, Etsy). Each receives only the data its job requires. Amazon data is not shared with any of them.")
sec(10, "Logging and monitoring", None, [
    "Server activity and errors are logged by Google Cloud, and every sign-in is recorded by Firebase. Our code never writes personal "
    "data into logs.",
    "Every use of an owner function in Hive Admin, allowed or refused, is recorded: who, what, which order, when, the result and the "
    "network it came from. The records can't be changed or deleted from the app. They hold no customer data.",
    "Access records and server logs are kept for at least 12 months (400 days).",
    "Every 14 days the system sums up the access records (people, refused attempts, shipping labels opened, refunds, deletions, new "
    "networks) and notifies the owners, who review it and sign it off in Hive Admin; it keeps reminding them until they do. The owners "
    "are also alerted to backend errors.",
])
sec(11, "Incident response", "Roles: the incident lead is Thiago Litzkow Vargas; Karina, co-owner, is the backup. The plan is reviewed "
    "every 6 months together with this policy.", [
    "Contain: on any suspected incident, revoke and rotate affected keys and tokens, disconnect the affected integration and secure "
    "the affected accounts.",
    "Assess: use the logs to work out what data was involved and how.",
    "Notify within 24 hours of detection: Amazon at security@amazon.com for any incident involving Amazon data; TikTok Shop for any "
    "incident involving TikTok Shop data; and affected customers and authorities as required by law.",
    "Fix and learn: correct the cause, restore service and update this policy if needed.",
])
sec(12, "Review", "The owners read this policy when it is adopted and review it at least every 6 months, and whenever the business "
    "adds a sales channel or changes how it handles data.")
S += [Spacer(1, 14), Paragraph(f"Approved by the owner of Little Hive House, {EFFECTIVE}. Version history: 1.0 (November 17, 2026); "
                               "1.1 (December 6, 2026): Amazon, password rules, test data, incident roles, 6-month review; "
                               f"1.2 ({EFFECTIVE}): vulnerability scans and deadlines, 12 months of access records, review every 2 weeks.", small)]


def footer(c, d):
    c.saveState()
    c.setFont("Jost", 7.5)
    c.setFillColor(SOFT)
    c.drawString(0.75 * inch, 0.5 * inch, f"Little Hive House · Information Security Policy · v{VERSION}")
    c.drawRightString(letter[0] - 0.75 * inch, 0.5 * inch, f"Page {d.page}")
    c.restoreState()


doc = SimpleDocTemplate(str(ROOT / "security-policy.pdf"), pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch,
                        topMargin=0.7 * inch, bottomMargin=0.8 * inch, title="Little Hive House · Information Security Policy",
                        author="Little Hive House")
doc.build(S, onFirstPage=footer, onLaterPages=footer)
print("ok")
