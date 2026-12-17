"""Render a print-ready DRMS layered block-architecture PNG."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).with_name("DRMS_Block_Architecture.png")

BG = "#EEF2F7"
INK = "#0F172A"
MUTED = "#475569"
WHITE = "#FFFFFF"

LAYERS = [
    {
        "id": "L1",
        "name": "Presentation",
        "tag": "Client SPA",
        "accent": "#2563EB",
        "band": "#DBEAFE",
        "blocks": [
            ("React SPA", "Vite 8  |  React 18  |  Tailwind"),
            ("Zustand Store", "Client state  |  Axios /api"),
            ("Leaflet Map", "District choropleth overlay"),
            ("Feature Pages", "7 operator views"),
        ],
    },
    {
        "id": "L2",
        "name": "API",
        "tag": "REST boundary",
        "accent": "#0F766E",
        "band": "#CCFBF1",
        "blocks": [
            ("FastAPI App", "Uvicorn :8000  |  CORS  |  lifespan"),
            ("Dashboard Facade", "GET /api/dashboard/{state}"),
            ("REST Routers", "predict  |  priority  |  alerts  |  reports"),
        ],
    },
    {
        "id": "L3",
        "name": "Decision",
        "tag": "Domain DSS",
        "accent": "#7C3AED",
        "band": "#EDE9FE",
        "blocks": [
            ("Flood Predictor", "XGBoost  |  12 features  |  score 0-10"),
            ("Priority Engine", "Weighted rank  |  action window"),
            ("Resource Optimizer", "Greedy allocation  |  Haversine"),
            ("Alert Rules", "Deterministic thresholds"),
        ],
    },
    {
        "id": "L4",
        "name": "Integration",
        "tag": "I/O + fallback",
        "accent": "#C2410C",
        "band": "#FFEDD5",
        "blocks": [
            ("Weather Service", "OpenWeather  |  simulation fallback"),
            ("Routing Service", "ORS driving  |  Haversine fallback"),
        ],
    },
    {
        "id": "L5",
        "name": "Data",
        "tag": "Startup load",
        "accent": "#0369A1",
        "band": "#E0F2FE",
        "blocks": [
            ("Unified CSV", "732 districts  |  37 states"),
            ("District GeoJSON", "Simplified boundary polygons"),
            ("Model Artefact", "flood_model.joblib pipeline"),
            ("Dispatch Roster", "State HQ coordinates"),
        ],
    },
    {
        "id": "L6",
        "name": "External",
        "tag": "Vendors",
        "accent": "#475569",
        "band": "#E2E8F0",
        "blocks": [
            ("OpenWeatherMap", "Current weather + 24h forecast"),
            ("OpenRouteService", "Road-network directions"),
        ],
    },
]

STEPS = [
    ("1", "Select state", "SPA → Zustand", "#2563EB"),
    ("2", "Hydrate CSV", "In-memory districts", "#0F766E"),
    ("3", "Weather DTO", "Live or simulated", "#C2410C"),
    ("4", "Score flood", "XGBoost 0–10", "#7C3AED"),
    ("5", "Rank & allocate", "Priority + gaps", "#6D28D9"),
    ("6", "Fire alerts", "Rule engine", "#DC2626"),
    ("7", "Map overlay", "GeoJSON join", "#0369A1"),
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = (
        ["segoeuib.ttf", "arialbd.ttf", "calibrib.ttf"]
        if bold
        else ["segoeui.ttf", "arial.ttf", "calibri.ttf"]
    )
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def measure(draw, text, fnt):
    b = draw.textbbox((0, 0), text, font=fnt)
    return b[2] - b[0], b[3] - b[1]


def center_text(draw, cx, y, text, fnt, fill):
    tw, th = measure(draw, text, fnt)
    draw.text((cx - tw / 2, y), text, font=fnt, fill=fill)
    return th


def rrect(draw, box, r, fill, outline=None, width=2):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def card_boxes(n, area_x0, area_w, gap, col_w):
    """Place n cards on a 4-column grid. Returns list of (x0, width)."""
    if n == 4:
        return [(area_x0 + i * (col_w + gap), col_w) for i in range(4)]
    if n == 3:
        total = 3 * col_w + 2 * gap
        start = area_x0 + (area_w - total) / 2
        return [(start + i * (col_w + gap), col_w) for i in range(3)]
    if n == 2:
        w = 2 * col_w + gap
        return [
            (area_x0, w),
            (area_x0 + 2 * (col_w + gap), w),
        ]
    raise ValueError(n)


def main():
    margin = 64
    header_h = 156
    rail_w = 200
    cols = 4
    gap = 20
    card_h = 118
    band_pad_y = 22
    layer_h = card_h + band_pad_y * 2
    chevron_gap = 36
    flow_h = 210
    footer_h = 56

    n_layers = len(LAYERS)
    body_h = n_layers * layer_h + (n_layers - 1) * chevron_gap
    W = 3400
    H = header_h + 36 + body_h + 28 + flow_h + footer_h + 24

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_title = font(48, True)
    f_sub = font(22)
    f_small = font(16)
    f_lid = font(26, True)
    f_lname = font(18, True)
    f_ltag = font(15)
    f_card = font(24, True)
    f_meta = font(16)
    f_section = font(18, True)
    f_step = font(20, True)
    f_step_s = font(15)
    f_num = font(18, True)
    f_foot = font(16)

    # Header
    d.rectangle((0, 0, W, header_h), fill="#0B1220")
    d.rectangle((0, header_h - 8, W, header_h), fill="#2563EB")
    d.text((margin, 36), "DRMS  ·  Disaster Relief Management System", font=f_title, fill=WHITE)
    d.text(
        (margin, 100),
        "Layered Block Architecture     ·     Flood Forecasting     ·     Severity Mapping     ·     Resource Optimisation",
        font=f_sub,
        fill="#93C5FD",
    )
    d.text((W - margin, 52), "Capstone  |  2026", font=f_sub, fill="#94A3B8", anchor="ra")
    d.text((W - margin, 92), "Layered DSS", font=f_small, fill="#64748B", anchor="ra")

    area_x0 = margin + rail_w + 28
    area_x1 = W - margin - 18
    area_w = area_x1 - area_x0
    col_w = (area_w - gap * (cols - 1)) / cols

    y = header_h + 36
    for i, layer in enumerate(LAYERS):
        y0, y1 = y, y + layer_h
        rrect(d, (margin, y0, W - margin, y1), 20, fill=layer["band"], outline=layer["accent"], width=3)

        rrect(d, (margin + 12, y0 + 14, margin + rail_w, y1 - 14), 14, fill=layer["accent"])
        cx = margin + 12 + (rail_w - 12) / 2
        center_text(d, cx, y0 + 32, layer["id"], f_lid, WHITE)
        center_text(d, cx, y0 + 68, layer["name"], f_lname, WHITE)
        center_text(d, cx, y0 + 98, layer["tag"], f_ltag, "#E2E8F0")

        cy0 = y0 + band_pad_y
        cy1 = cy0 + card_h
        placed = card_boxes(len(layer["blocks"]), area_x0, area_w, gap, col_w)
        for (x0, cw), (title, meta) in zip(placed, layer["blocks"]):
            rrect(d, (x0, cy0, x0 + cw, cy1), 14, fill=WHITE, outline=layer["accent"], width=2)
            d.rectangle((x0 + 4, cy0 + 16, x0 + 12, cy1 - 16), fill=layer["accent"])
            d.text((x0 + 28, cy0 + 28), title, font=f_card, fill=INK)
            d.text((x0 + 28, cy0 + 70), meta, font=f_meta, fill=MUTED)

        if i < n_layers - 1:
            mx = W / 2
            gy = y1 + 8
            d.polygon(
                [(mx - 16, gy), (mx + 16, gy), (mx, gy + chevron_gap - 16)],
                fill=layer["accent"],
            )
            y = y1 + chevron_gap
        else:
            y = y1

    fy = y + 24
    rrect(d, (margin, fy, W - margin, fy + flow_h), 20, fill=WHITE, outline="#2563EB", width=3)
    d.rectangle((margin + 3, fy + 3, margin + 16, fy + flow_h - 3), fill="#2563EB")
    d.text((margin + 36, fy + 16), "PRIMARY REQUEST PATH", font=f_section, fill="#1D4ED8")
    d.text(
        (margin + 320, fy + 18),
        "Operator selects a state  →  one coarse-grained API call  →  engines  →  map overlay",
        font=f_meta,
        fill=MUTED,
    )

    n = len(STEPS)
    sx0 = margin + 36
    sx1 = W - margin - 36
    sw = sx1 - sx0
    sgap = 14
    box_w = (sw - sgap * (n - 1)) / n
    by = fy + 58
    bh = 128
    for i, (num, title, sub, col) in enumerate(STEPS):
        x0 = sx0 + i * (box_w + sgap)
        rrect(d, (x0, by, x0 + box_w, by + bh), 14, fill="#F8FAFC", outline=col, width=3)
        d.ellipse((x0 + box_w / 2 - 18, by + 14, x0 + box_w / 2 + 18, by + 50), fill=col)
        nw, nh = measure(d, num, f_num)
        d.text((x0 + box_w / 2 - nw / 2, by + 20), num, font=f_num, fill=WHITE)
        center_text(d, x0 + box_w / 2, by + 62, title, f_step, INK)
        center_text(d, x0 + box_w / 2, by + 94, sub, f_step_s, MUTED)
        if i < n - 1:
            ax = x0 + box_w + 2
            ay = by + bh / 2
            d.polygon([(ax, ay - 6), (ax + 10, ay), (ax, ay + 6)], fill=col)

    d.text(
        (margin, H - 36),
        "Quality attributes:  Modifiability (engines isolated)   ·   Availability (vendor fallback)   ·   Performance (startup load)   ·   Explainability (rules beside ML)",
        font=f_foot,
        fill=MUTED,
    )
    d.text(
        (W - margin, H - 36),
        "Source: flood-dashboard  ·  FastAPI + XGBoost + React",
        font=f_foot,
        fill="#94A3B8",
        anchor="ra",
    )

    img.save(OUT, "PNG", dpi=(300, 300))
    print(f"Wrote {OUT.resolve()}  {img.size}  file={OUT.stat().st_size}")


if __name__ == "__main__":
    main()
