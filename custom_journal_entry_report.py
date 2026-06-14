# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
#
# output_path = "Journal_Entry_Bill.pdf"  # apna path likho
# W, H = A4
# #ye A4 page reportlab ki size ste karta hai 210mm * 297mm point maikam karta hai
# # A4 page ka matlb 595.27 points Wide (W) or 841.89 points High (h)
# c = canvas.Canvas(output_path, pagesize=A4)
# #Canvas.Canvas ye Ek blank paper wise hai ju ek drawing set kataa hai
#
# def y(top):
#     return H - top
# # def y (top) ye ek function ha ju total height (H) apko bataya huwa distance minus -
# # karta hai eska fiada kia hai fiada ye hai eska ki ek pge peer upar top mi ap
# #colculation kaskati hun
#
# def draw_text(text, x, top, font="Helvetica", size=10):
#     c.setFont(font, size)
#     c.setFillColorRGB(0, 0, 0)
#     c.drawString(x, y(top + size), text)
#
# # ye Draw_text ju hai ye left side pe font align karta ha set kart hai
# #or ye
#
# def draw_text_right(text, x_right, top, font="Helvetica", size=10):
#     c.setFont(font, size)
#     c.setFillColorRGB(0, 0, 0)
#     c.drawRightString(x_right, y(top + size), text)
#
# #or ye draw_text_right mi font agn karta hai
# #or Hline c.line use karki ek table boorder over footer keleye ek hoizental
# #line define karta hai
#
# def hline(x1, x2, top, thickness=0.5):
#     c.setStrokeColorRGB(0.129, 0.145, 0.161)
#     c.setLineWidth(thickness)
#     c.line(x1, y(top), x2, y(top))
# # or Hline c.line use karki ek table boorder over footer keleye ek hoizental
# # #line define karta hai
#
# # ── Yahan apna data daalo ─────────────────────────────────────────────────────
# company_name    = "Fortek Pvt Ltd."
# company_addr1   = "Plot 33-40, South Side, Gulberg Empire, 2nd Floor, Gulberg"
# company_addr2   = "Greens Executive Block Islamabad, 44000, Pakistan"
# company_addr3   = "Executive Block Gulberg Green"
# company_zip     = "44000"
# company_country = "Pakistan"
# company_phone   = "+92-(51)8742663"
# company_email   = "admin@fortek.com.pk"
# company_web     = "https://fortek.com.pk/"
#
# vendor_name     = "Adamjee Durabuilt"
# bill_number     = "BILL/2026/05/0010"
# bill_date       = "05/14/2026"
# source          = "P00028"
# acct_date       = "05/14/2026"
#
# products = [
#     {
#         "name": "T-Shirt (Red, M)",
#         "qty": "10.00",
#         "price": "100.00",
#         "taxes": "",
#         "amount": "1,000.00 Rs.",
#         "segment": "IT Infra Structure-Converged Infrastructure"
#     },
#     # Aur products add karo yahan agar hon
# ]
#
# untaxed = "1,000.00"
# total   = "1,000.00"
# # ─────────────────────────────────────────────────────────────────────────────
#
# # Company info
# draw_text(company_name,    26.2, 33.6, font="Helvetica-Bold", size=10)
# draw_text(company_addr1,   26.2, 49.0, size=8)
# draw_text(company_addr2,   26.2, 64.3, size=8)
# draw_text(company_addr3,   26.2, 79.7, size=8)
# draw_text(company_zip,     26.2, 95.1, size=8)
# draw_text(company_country, 26.2, 110.4, size=8)
#
# # Vendor + Bill title
# draw_text(vendor_name, 343.0, 176.8, size=10)
# draw_text(f"Vendor Bill  {bill_number}", 26.2, 207.7,
#           font="Helvetica-Bold", size=14)
#
# # Date / Source
# draw_text("Date",    26.2,  239.5, font="Helvetica-Bold", size=9)
# draw_text("Source", 297.6,  239.5, font="Helvetica-Bold", size=9)
# draw_text(bill_date, 26.2,  254.9, size=9)
# draw_text(source,   297.6,  254.9, size=9)
#
# # Accounting Date / Journal / Bill Date
# draw_text("Accounting Date", 26.2,  285.6, font="Helvetica-Bold", size=9)
# draw_text("Journal",        207.4,  285.6, font="Helvetica-Bold", size=9)
# draw_text("Bill Date",      388.5,  285.6, font="Helvetica-Bold", size=9)
# draw_text(acct_date,         26.2,  301.0, size=9)
# draw_text("Vendor Bills",   207.4,  301.0, size=9)
# draw_text(bill_date,        388.5,  301.0, size=9)
#
# # Line items headers
# draw_text("Description",    26.2,  336.8, font="Helvetica-Bold", size=9)
# draw_text("Quantity",      138.9,  336.8, font="Helvetica-Bold", size=9)
# draw_text("Unit Price",    193.3,  336.8, font="Helvetica-Bold", size=9)
# draw_text("Taxes",         250.9,  336.8, font="Helvetica-Bold", size=9)
# draw_text("Amount Segment",311.0,  336.8, font="Helvetica-Bold", size=9)
# hline(26.2, 569.0, 352.0, thickness=0.8)
#
# # Products rows — dynamic
# row_y = 363.0
# for p in products:
#     draw_text(p["name"],    26.2,  row_y, size=9)
#     draw_text(f"{p['qty']} Units", 138.9, row_y, size=9)
#     draw_text(p["price"],  193.3,  row_y, size=9)
#     draw_text(p["taxes"],  250.9,  row_y, size=9)
#     draw_text(p["amount"], 311.0,  row_y, size=9)
#     draw_text(p["segment"],357.8,  row_y + 10, size=8)
#     row_y += 25  # agli row
#
# # Totals
# tot_y = row_y + 30
# draw_text("Untaxed Amount", 343.0, tot_y,      font="Helvetica-Bold", size=9)
# draw_text(f"{untaxed} Rs.", 513.9, tot_y,       size=9)
# hline(343.0, 569.0, tot_y + 17, thickness=0.6)
# draw_text("Total",          343.0, tot_y + 25, font="Helvetica-Bold", size=9)
# draw_text(f"{total} Rs.",   513.3, tot_y + 25, font="Helvetica-Bold", size=9)
#
# # Footer
# hline(26.2, 569.0, 752.0, thickness=0.6)
# draw_text(company_phone, 26.2,   760.5, size=8)
# draw_text(company_email, 109.1,  760.5, size=8)
# draw_text(company_web,   209.1,  760.5, size=8)
# draw_text_right("Page 1 / 1", 569.0, 760.5, size=8)
#
# c.save()
# print("PDF ban gaya:", output_path)