def css(dark=False):
    if dark:
        bg,card,fg,muted,border="#111827","#1f2937","#f9fafb","#cbd5e1","#374151"
    else:
        bg,card,fg,muted,border="#f7f8fc","#ffffff","#1c283f","#64748b","#e4e7f1"
    return f"""<style>
    .stApp{{background:{bg};color:{fg}}}
    .block-container{{max-width:1150px;padding-top:1.4rem}}
    .briefly-card{{background:{card};border:1px solid {border};border-radius:18px;padding:1rem 1.2rem;margin:.5rem 0}}
    .briefly-muted{{color:{muted}}}
    div[data-testid="stMetric"]{{background:{card};padding:12px;border-radius:12px;border:1px solid {border}}}
    h1,h2,h3{{letter-spacing:-.02em}}
    </style>"""
