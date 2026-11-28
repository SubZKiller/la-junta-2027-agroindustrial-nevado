import os
import matplotlib.pyplot as plt
import numpy as np
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
CHART_DIR = os.path.join(OUT_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# Palette: Clean executive navy / slate / teal / amber
NAVY = RGBColor(15, 39, 68)
BLUE = RGBColor(29, 91, 166)
TEAL = RGBColor(13, 148, 136)
AMBER = RGBColor(217, 119, 6)
SLATE = RGBColor(71, 85, 105)
LIGHT_BG = RGBColor(248, 250, 252)
CARD_BG = RGBColor(241, 245, 249)
WHITE = RGBColor(255, 255, 255)
BORDER = RGBColor(203, 213, 225)
DARK_TEXT = RGBColor(15, 23, 42)


def make_charts():
    # Chart 1: Base scenario monthly allocation (Ene-Dic)
    months = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    i4_base = [0, 0, 0, 700.00, 0, 0, 0, 0, 0, 0, 0, 0]
    reinv_base = [0, 0, 0, 150.41, 500.41, 500.41, 500.41, 500.41, 500.41, 500.41, 500.41, 500.41]
    ret_base = [0, 0, 0, 150.41, 500.41, 500.41, 500.41, 500.41, 500.41, 500.41, 500.41, 500.41]

    fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=200)
    x = np.arange(len(months))
    b1 = ax.bar(x, i4_base, label="Cierre I4 ($700 M)", color="#d97706")
    b2 = ax.bar(x, reinv_base, bottom=i4_base, label="Nueva reinversión (50 %)", color="#1d5ba6")
    bottom2 = np.array(i4_base) + np.array(reinv_base)
    b3 = ax.bar(x, ret_base, bottom=bottom2, label="Caja retenida Tesorería (50 %)", color="#0d9488")

    ax.set_xticks(x)
    ax.set_xticklabels(months, fontsize=10)
    ax.set_ylabel("COP millones", fontsize=10)
    ax.set_title("Escenario Base: Destino mensual del flujo identificado ($9.007,38 M/año)", fontsize=11.5, fontweight="bold", pad=12, color="#0f2744")
    ax.set_ylim(0, 1180)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=9)

    # Annotate April and May-Dec totals
    ax.text(3, 1020, "$1.000,82 M\n(I4 100% cubierta)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#0f2744")
    ax.text(7.5, 1020, "$1.000,82 M/mes (May–Dic)\n$500,41 M reinv. + $500,41 M caja", ha="center", va="bottom", fontsize=8.5, color="#334155")

    plt.tight_layout()
    c1_path = os.path.join(CHART_DIR, "base_mensual.png")
    plt.savefig(c1_path)
    plt.close(fig)

    # Chart 2: 3 scenarios comparison
    scenarios = ["Pesimista\n(25 %, tope $150 M)", "Base\n(50 %)", "Positivo\n(60 %)"]
    cierre_i4 = [700.00, 700.00, 700.00]
    nueva_reinv = [150.00, 4153.69, 6495.06]
    caja_ret = [4034.18, 4153.69, 4451.07]

    fig, ax = plt.subplots(figsize=(7.6, 4.0), dpi=200)
    x = np.arange(len(scenarios))
    w = 0.5
    ax.bar(x, cierre_i4, width=w, label="Cierre I4 ($700 M)", color="#d97706")
    ax.bar(x, nueva_reinv, width=w, bottom=cierre_i4, label="Nueva reinversión 2027", color="#1d5ba6")
    bottom_s = np.array(cierre_i4) + np.array(nueva_reinv)
    ax.bar(x, caja_ret, width=w, bottom=bottom_s, label="Caja retenida (Tesorería)", color="#0d9488")

    totals = [4884.18, 9007.38, 11646.13]
    for idx, tot in enumerate(totals):
        ax.text(idx, tot + 250, f"${tot:,.2f} M".replace(",", "X").replace(".", ",").replace("X", "."), ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#0f2744")

    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=10)
    ax.set_ylabel("COP millones", fontsize=10)
    ax.set_title("Comparativo anual por escenario (Flujo identificado 2027)", fontsize=11.5, fontweight="bold", pad=12, color="#0f2744")
    ax.set_ylim(0, 13400)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=9)

    plt.tight_layout()
    c2_path = os.path.join(CHART_DIR, "escenarios.png")
    plt.savefig(c2_path)
    plt.close(fig)

    # Chart 3: Visual 12-month timeline with bifurcations
    fig, ax = plt.subplots(figsize=(11.8, 4.3), dpi=200)
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-2.4, 2.5)
    ax.axis("off")

    months_t = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    # Main timeline spine
    ax.plot([0, 11], [0.2, 0.2], color="#0f2744", linewidth=3.5, zorder=1)
    node_colors = [
        "#64748b", "#64748b", "#64748b",  # Ene-Mar
        "#d97706", "#1d5ba6", "#0d9488",  # Abr-Jun
        "#1d5ba6", "#1d5ba6", "#1d5ba6",  # Jul-Sep
        "#1d5ba6", "#0f2744", "#0f2744",  # Oct-Dic
    ]
    for i, m in enumerate(months_t):
        ax.scatter(i, 0.2, s=220, color=node_colors[i], edgecolor="white", linewidth=2, zorder=3)
        ax.text(i, 0.2, str(i + 1), ha="center", va="center", color="white", fontsize=8.5, fontweight="bold", zorder=4)
        ax.text(i, -0.12, m, ha="center", va="top", color="#0f2744", fontsize=10, fontweight="bold")

    # Top lane: Base / Positivo milestones
    top_boxes = [
        (1.0, 1.45, "ENE – MAR · Preparación\nCapEx $10.000 M · $0 reinversión\n(Mar: $121,1 M G3 en Positivo)", "#e2e8f0", "#334155"),
        (3.0, 1.45, "ABR · Hito I4\nBase/Pos: I4 100 % ($700 M)\nAbre reinversión", "#fef3c7", "#92400e"),
        (5.0, 1.45, "JUN · PRV-07\nVence sin multa ($300 M)\nValida ahorro > +3 %", "#ccfbf1", "#115e59"),
        (6.8, 1.45, "JUL · Arranque I4\n+33 % café · Verifica\nmargen y recompras", "#dbeafe", "#1e40af"),
        (9.3, 1.45, "AGO – OCT · Control\nOTIF ≥ 92 % · Recompras\n180 d · G4/G5 escalan", "#dbeafe", "#1e40af"),
        (11.0, 1.45, "NOV–DIC\nPico dic.\nCierre 2028", "#e2e8f0", "#0f2744"),
    ]
    for x_pos, y_pos, txt, bg_c, fg_c in top_boxes:
        ax.text(
            x_pos, y_pos, txt, ha="center", va="center", fontsize=8.2, fontweight="bold", color=fg_c,
            bbox=dict(boxstyle="round,pad=0.38", facecolor=bg_c, edgecolor=fg_c, linewidth=1.1)
        )

    # Arrows from timeline to top lane
    for x_src, x_dst in [(1.0, 1.0), (3.0, 3.0), (5.0, 5.0), (6.0, 6.8), (8.5, 9.3), (11.0, 11.0)]:
        ax.annotate("", xy=(x_dst, 0.92), xytext=(x_src, 0.36), arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.2))

    # Bottom lane: Bifurcations (SI -> ENTONCES)
    bot_boxes = [
        (3.2, -1.35, "BIFURCACIÓN ABRIL (Costa)\n• < $501,7 M: congela reinversión\n• $501,7–$699,9 M: Pesimista (cierra I4 en May)\n• ≥ $700 M: cierra I4 y abre reinv. en Abr", "#fff7ed", "#9a3412"),
        (6.6, -1.35, "BIFURCACIÓN MAY–JUN\n• Subir de % exige 2 cierres seguidos\n• Bajar de % es inmediato al cierre\n• Pesimista: tope $150 M se agota en Jun", "#f1f5f9", "#1e293b"),
        (9.9, -1.35, "BIFURCACIÓN JUL–DIC\n• OTIF < 92 %: G5 frena y corrige ruta\n• Sin evidencia: cupo vuelve a Tesorería\n• Pesimista Jul–Dic: 100 % a Tesorería", "#fef2f2", "#991b1b"),
    ]
    for x_pos, y_pos, txt, bg_c, fg_c in bot_boxes:
        ax.text(
            x_pos, y_pos, txt, ha="center", va="center", fontsize=8.0, color=fg_c,
            bbox=dict(boxstyle="round,pad=0.4", facecolor=bg_c, edgecolor=fg_c, linewidth=1.1)
        )

    for x_src, x_dst in [(3.0, 3.2), (5.0, 6.6), (8.5, 9.9)]:
        ax.annotate("", xy=(x_dst, -0.78), xytext=(x_src, -0.32), arrowprops=dict(arrowstyle="->", color="#9a3412", lw=1.2, ls="--"))

    ax.text(-0.4, 2.32, "Ruta Base / Positivo (hitos mensuales)", fontsize=9.5, fontweight="bold", color="#0f2744")
    ax.text(-0.4, -2.28, "Bifurcaciones de control (SI cae flujo, OTIF o falta evidencia → ENTONCES)", fontsize=9.5, fontweight="bold", color="#9a3412")

    plt.tight_layout()
    c3_path = os.path.join(CHART_DIR, "linea_tiempo_bifurcaciones.png")
    plt.savefig(c3_path)
    plt.close(fig)

    return c1_path, c2_path, c3_path


def add_header(slide, title, subtitle, page_num):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Title
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(11.4), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = "Calibri"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = NAVY

    # Subtitle
    sb = slide.shapes.add_textbox(Inches(0.6), Inches(0.82), Inches(11.8), Inches(0.4))
    stf = sb.text_frame
    stf.word_wrap = True
    sp = stf.paragraphs[0]
    sp.text = subtitle
    sp.font.name = "Calibri"
    sp.font.size = Pt(13)
    sp.font.color.rgb = SLATE

    # Footer
    fb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.3))
    ftf = fb.text_frame
    fp = ftf.paragraphs[0]
    fp.text = f"Agroindustrial Nevado S.A.S. · Plan de Reinversión Mensual 2027 (Cifras en millones de COP)   |   {page_num} / 7"
    fp.font.name = "Calibri"
    fp.font.size = Pt(9.5)
    fp.font.color.rgb = SLATE


def add_card(slide, left, top, width, height, title, big_value, desc, accent=BLUE):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = BORDER
    card.line.width = Pt(1)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.1), Inches(height))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.14), Inches(width - 0.35), Inches(height - 0.25))
    tf = tb.text_frame
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = "Calibri"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = SLATE

    p2 = tf.add_paragraph()
    p2.text = big_value
    p2.font.name = "Calibri"
    p2.font.size = Pt(24)
    p2.font.bold = True
    p2.font.color.rgb = NAVY
    p2.space_before = Pt(4)
    p2.space_after = Pt(4)

    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.name = "Calibri"
    p3.font.size = Pt(11.5)
    p3.font.color.rgb = DARK_TEXT


def style_cell(cell, text, bold=False, bg=None, fg=DARK_TEXT, size=11, align=PP_ALIGN.LEFT):
    if bg is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = "Calibri"
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = fg


def build_pptx(c1_path, c2_path, c3_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # --- SLIDE 1: PORTADA ---
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.85), Inches(1.1), Inches(11.6), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = "AGROINDUSTRIAL NEVADO S.A.S. · LA JUNTA DE 2027"
    p0.font.name = "Calibri"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = RGBColor(147, 197, 253)

    p1 = tf.add_paragraph()
    p1.text = "Plan de Reinversión Mensual 2027"
    p1.font.name = "Calibri"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.space_before = Pt(10)

    p2 = tf.add_paragraph()
    p2.text = "Cómo completar los $700 M faltantes de la línea de café (I4) antes de julio y reinvertir el flujo mensual con control estricto de caja."
    p2.font.name = "Calibri"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(226, 232, 240)
    p2.space_before = Pt(12)

    kpis = [
        ("PRESUPUESTO INICIAL", "$10.000 M", "Acuerdo de Mesa (5/5 firmas) + Plan B TR-05 ($0 CapEx)"),
        ("PRIORIDAD #1 · ABRIL", "$700 M", "Completa I4 a $5.500 M con el flujo de la Costa antes de julio"),
        ("REINVERSIÓN BASE (50 %)", "$4.153,69 M", "Mismo monto retenido en Tesorería ($4.153,69 M) como respaldo"),
    ]
    for i, (t, v, d) in enumerate(kpis):
        x = 0.85 + i * 3.95
        c = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(4.0), Inches(3.65), Inches(2.2))
        c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(26, 56, 94)
        c.line.color.rgb = RGBColor(59, 130, 246)
        c.line.width = Pt(1.2)
        ktb = s1.shapes.add_textbox(Inches(x + 0.25), Inches(4.2), Inches(3.15), Inches(1.8))
        ktf = ktb.text_frame
        ktf.word_wrap = True
        kp1 = ktf.paragraphs[0]
        kp1.text = t
        kp1.font.name = "Calibri"
        kp1.font.size = Pt(11)
        kp1.font.bold = True
        kp1.font.color.rgb = RGBColor(147, 197, 253)
        kp2 = ktf.add_paragraph()
        kp2.text = v
        kp2.font.name = "Calibri"
        kp2.font.size = Pt(28)
        kp2.font.bold = True
        kp2.font.color.rgb = WHITE
        kp2.space_before = Pt(6)
        kp2.space_after = Pt(6)
        kp3 = ktf.add_paragraph()
        kp3.text = d
        kp3.font.name = "Calibri"
        kp3.font.size = Pt(12)
        kp3.font.color.rgb = RGBColor(226, 232, 240)

    # --- SLIDE 2: REGLA DE CIERRE MENSUAL ---
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "Cómo funciona la regla de cierre mensual", "Cuatro candados financieros para no gastar dinero que aún no ha entrado a caja", 2)

    rules = [
        ("1. Caja real primero", "Solo caja verificada", "Finanzas concilia cobros y ahorros efectivos cada cierre de mes. Si el efectivo libre es menor al proyectado, reduce el desembolso automáticamente.", BLUE),
        ("2. Prioridad absoluta: I4", "$700 M desde abril", "Desde abril se separa primero el flujo neto de la Costa para completar los $5.500 M de la nueva línea de café antes de su arranque en julio.", AMBER),
        ("3. Política de reinversión", "25 % / 50 % / 60 %", "Una vez cubierta I4, se reinvierte 25 % en Pesimista (tope $150 M), 50 % en Base y 60 % en Positivo. El saldo restante permanece en Tesorería.", TEAL),
        ("4. Gatillos de control", "Baja en 1 mes · Sube en 2", "Si el flujo de Costa cae por debajo del umbral ($501,7 / $878,6 / $1.120 M), baja de escenario de inmediato. Subir exige 2 cierres consecutivos.", NAVY),
    ]
    coords = [(0.6, 1.55), (6.8, 1.55), (0.6, 4.25), (6.8, 4.25)]
    for (title, val, desc, col), (lx, ty) in zip(rules, coords):
        add_card(s2, lx, ty, 5.9, 2.4, title, val, desc, accent=col)

    # --- SLIDE 3: COBERTURA DE I4 Y FLUJO BASE ---
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "Escenario Base: I4 se cubre en abril y abre reinversión", "Flujo de la Costa desde abril ($878,60 M/mes) + ahorros verificados de planta, mantenimiento y calidad", 3)

    s3.shapes.add_picture(c1_path, Inches(0.55), Inches(1.45), width=Inches(8.2))

    add_card(s3, 9.0, 1.55, 3.7, 1.55, "ENE – MAR 2027", "$0 comprometido", "Se fija línea base y se ejecuta el presupuesto inicial de $10.000 M.", SLATE)
    add_card(s3, 9.0, 3.3, 3.7, 1.75, "CIERRE DE ABRIL", "$700 M cubiertos", "Costa ($878,60 M) cubre el 100 % de I4 y libera $150,41 M para reinvertir.", AMBER)
    add_card(s3, 9.0, 5.25, 3.7, 1.55, "MAY – DIC (8 MESES)", "$500,41 M/mes", "Se reinvierte el 50 % ($4.153,69 M/año) y Tesorería retiene el otro 50 %.", TEAL)

    # --- SLIDE 4: LÍNEA DE TIEMPO Y BIFURCACIONES ---
    s_tl = prs.slides.add_slide(blank)
    add_header(s_tl, "Línea de tiempo 2027 y bifurcaciones mes a mes", "Qué ocurre cada mes en ruta Base/Positivo y qué decisión automática se activa si cambia el flujo o el OTIF", 4)
    s_tl.shapes.add_picture(c3_path, Inches(0.55), Inches(1.45), width=Inches(12.2))

    tl_note = s_tl.shapes.add_textbox(Inches(0.6), Inches(6.05), Inches(12.1), Inches(0.85))
    tltf = tl_note.text_frame
    tltf.word_wrap = True
    tlp = tltf.paragraphs[0]
    tlp.text = "Regla de oro de las bifurcaciones: en Pesimista ($501,70 M/mes Costa), I4 se completa en mayo y el tope de $150 M se agota en junio (Jul–Dic va 100 % a Tesorería: $4.034,18 M). En Base y Positivo, abril cubre I4 y la reinversión opera hasta diciembre."
    tlp.font.name = "Calibri"
    tlp.font.size = Pt(11.5)
    tlp.font.color.rgb = DARK_TEXT

    # --- SLIDE 5: COMPARATIVO 3 ESCENARIOS ---
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "Comparativo anual: Pesimista, Base y Positivo", "Incluso en el peor escenario, I4 queda cubierta en mayo antes del arranque de julio y Tesorería retiene más de $4.000 M", 5)

    s4.shapes.add_picture(c2_path, Inches(0.55), Inches(1.5), width=Inches(6.9))

    rows, cols = 4, 4
    tbl_shape = s4.shapes.add_table(rows, cols, Inches(7.65), Inches(1.65), Inches(5.1), Inches(2.9))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.25)
    tbl.columns[1].width = Inches(1.25)
    tbl.columns[2].width = Inches(1.3)
    tbl.columns[3].width = Inches(1.3)

    headers = ["Escenario", "Cierre I4", "Reinversión", "Tesorería"]
    for c_idx, h in enumerate(headers):
        style_cell(tbl.cell(0, c_idx), h, bold=True, bg=NAVY, fg=WHITE, size=10.5, align=PP_ALIGN.CENTER)

    data = [
        ["Pesimista (25 %)", "Abr–May ($700 M)", "$150,00 M", "$4.034,18 M"],
        ["Base (50 %)", "Abril ($700 M)", "$4.153,69 M", "$4.153,69 M"],
        ["Positivo (60 %)", "Abril ($700 M)", "$6.495,06 M", "$4.451,07 M"],
    ]
    for r_idx, row in enumerate(data, start=1):
        bg_c = WHITE if r_idx % 2 == 1 else CARD_BG
        for c_idx, val in enumerate(row):
            style_cell(tbl.cell(r_idx, c_idx), val, bold=(c_idx == 0), bg=bg_c, size=10.5, align=PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT)

    add_card(
        s4, 7.65, 4.8, 5.1, 1.95,
        "TOPE DEL ESCENARIO PESIMISTA", "$150,00 M máx.",
        "Retorno del caso ($10.850 M) menos inversión inicial ($10.000 M) y cierre I4 ($700 M). Se agota entre mayo y junio; de julio a diciembre todo va a Tesorería.",
        AMBER
    )

    # --- SLIDE 6: CÓMO EL ROI DE CADA GRUPO APOYA LAS ÁREAS SIN INVERSIÓN ---
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "Cómo el ROI de cada grupo financia las áreas sin inversión", "El flujo conjunto (G1–G5) cubre I4 ($700 M) en abril/mayo y luego reparte el 25/50/60 % para fondear I2 Fase 2, G4 sin I8 y OTIF", 6)

    tbl5_shape = s5.shapes.add_table(6, 5, Inches(0.6), Inches(1.5), Inches(12.1), Inches(4.5))
    t5 = tbl5_shape.table
    widths = [Inches(2.3), Inches(1.85), Inches(1.0), Inches(1.85), Inches(5.1)]
    for i, w in enumerate(widths):
        t5.columns[i].width = w

    h5 = ["Grupo / Aporte mensual", "Aporte 2027 (Base)", "% Cupo", "Cupo 2027 (Base)", "Área sin inversión que apoya en la línea de tiempo"]
    for i, h in enumerate(h5):
        style_cell(t5.cell(0, i), h, bold=True, bg=NAVY, fg=WHITE, size=10.5, align=PP_ALIGN.CENTER if i in (1, 2, 3) else PP_ALIGN.LEFT)

    rows5 = [
        ["G1 · Operaciones ($25,24 M/mes)", "$227,16 M (Abr–Dic)", "29 %", "$1.204,58 M", "Completa I4 (+$700 M) y estabiliza arranque de café + turno noche hasta dic."],
        ["G2 · Mantenimiento ($11,38 M/mes)", "$102,42 M (Abr–Dic)", "28 %", "$1.162,99 M", "Destraba Costa (ESP-L2-B) y pre-fondea I2 Fase 2 ($2.200 M) para 2028 (52,9 % Base / 82,7 % Pos.)."],
        ["G3 · Calidad ($85,60 M/mes)", "$770,40 M (Abr–Dic)", "7 %", "$290,77 M", "En Positivo aporta desde marzo ($121,09 M); sostiene fondo común y muestreo PRV-07."],
        ["G4 · Comercial ($318,60 M/mes)", "$1.911,60 M (Jul–Dic)", "12 %", "$498,45 M", "Sustituye a I8 ($0 inicial): financia seguimiento a 180 d con margen positivo sin descuentos."],
        ["G5 · Logística (TR-05 Costa)", "$5.995,80 M (Abr–Dic)", "24 %", "$996,90 M", "Evita I5 ($2.400 M), cierra I4 en abril/mayo y blinda OTIF ≥ 92 % en cadenas."],
    ]
    for r_i, row in enumerate(rows5, start=1):
        bg_c = WHITE if r_i % 2 == 1 else CARD_BG
        for c_i, val in enumerate(row):
            style_cell(t5.cell(r_i, c_i), val, bold=(c_i in (0, 1)), bg=bg_c, size=10.8, align=PP_ALIGN.CENTER if c_i in (1, 2, 3) else PP_ALIGN.LEFT)

    note_tb = s5.shapes.add_textbox(Inches(0.6), Inches(6.18), Inches(12.1), Inches(0.65))
    ntf = note_tb.text_frame
    ntf.word_wrap = True
    np0 = ntf.paragraphs[0]
    np0.text = "Nota Pesimista ($150 M tope): G1 $43,50 M · G2 $42,00 M · G3 $10,50 M · G4 $18,00 M · G5 $36,00 M. Si un área no presenta evidencia o compra justificada, su cupo queda en Tesorería."
    np0.font.name = "Calibri"
    np0.font.size = Pt(11)
    np0.font.color.rgb = SLATE

    # --- SLIDE 7: CONCILIACIÓN Y 3 DECISIONES ---
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "Conciliación financiera y 3 aprobaciones solicitadas", "Por qué el presupuesto de caja es más conservador que el retorno del caso y qué debe aprobar La Junta hoy", 7)

    add_card(
        s6, 0.6, 1.5, 5.8, 5.2,
        "CONCILIACIÓN CONSERVADORA (SIN DOBLE CONTEO)",
        "$9.007,38 M vs. $15.530,50 M",
        "En Base, el plan solo calendariza $9.007,38 M porque:\n\n"
        "• No suma los $415,60 M/mes de café desde julio ni los $789 M/año de sellado hasta separar pedidos ya contados en otras líneas.\n\n"
        "• No cuenta multas evitadas ($150 M TR-03 + $300 M PRV-07) ni CapEx descartado ($2.400 M I5) como efectivo líquido.\n\n"
        "• Reconoce el ahorro real solo contra órdenes y facturas comparables.",
        TEAL
    )

    decisions = [
        ("DECISIÓN 1 · CIERRE DE I4", "Autorizar $700 M adicionales", "Separar $700 M del flujo neto de la Costa desde abril sobre los $4.800 M firmados.", AMBER),
        ("DECISIÓN 2 · REGLA DE CAJA", "Aprobar 25 % / 50 % / 60 %", "Con descenso inmediato si cae el flujo y 2 cierres consecutivos para subir de nivel.", BLUE),
        ("DECISIÓN 3 · REPARTO DE CUPOS", "Aprobar 29 / 28 / 7 / 12 / 24 %", "Dividir el 48 % de I4 por mitades entre G1 y G5 para gestionar la nueva reinversión.", NAVY),
    ]
    for idx, (t, v, d, col) in enumerate(decisions):
        add_card(s6, 6.75, 1.5 + idx * 1.8, 5.95, 1.6, t, v, d, accent=col)

    out_pptx = os.path.join(OUT_DIR, "Presentacion_Plan_Reinversion_2027.pptx")
    prs.save(out_pptx)
    print(f"Saved PPTX: {out_pptx}")


if __name__ == "__main__":
    c1, c2, c3 = make_charts()
    build_pptx(c1, c2, c3)
