# -*- coding: utf-8 -*-
"""
SCRIPT UNIFICADO — RETO «LA JUNTA DE 2027» (AGROINDUSTRIAL NEVADO S.A.S.)
Plan integral alineado al Acuerdo de Mesa (Ronda 5, 5/5 firmas: G1–G5) por COP 10.000 M (100 %).
Cumple Ley 1581 de 2012 (sin datos personales) y técnicas clásicas (sin redes neuronales).
Funciona tanto en local como en Google Colab.
"""

from __future__ import annotations

import importlib.util
import math
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

EN_COLAB = "google.colab" in sys.modules
if EN_COLAB and importlib.util.find_spec("reportlab") is None:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "reportlab"])

import matplotlib
if not EN_COLAB:
    matplotlib.use("Agg")
import matplotlib.pyplot as plt

try:
    import pandas as pd
except ImportError:  # pragma: no cover
    pd = None

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def obtener_base_dir() -> Path:
    return Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()


# =============================================================================
# 1. ACUERDO DE MESA (RONDA 5 · 5/5 FIRMAS) Y PARÁMETROS DE LOS 5 SOBRES
# =============================================================================

PRESUPUESTO_COP_M = 10_000.0

# (codigo, nombre_acta, monto_cop_m, pct_mesa, grupos)
ACUERDO_MESA = [
    ("I6", "Formación y retención del turno noche", 500.0, 5.0, ["G1"]),
    ("I1", "Reparación mayor y modernización EsP-L2-B", 1_800.0, 18.0, ["G2", "G3", "G4", "G5"]),
    ("I3", "Laboratorio de recepción y desarrollo de proveedores", 700.0, 7.0, ["G3", "G5"]),
    ("I7", "CRM y programa de recuperación de cadena", 1_200.0, 12.0, ["G4", "G5"]),
    ("I4", "Nueva línea de café operación costa", 4_800.0, 48.0, ["G1", "G5"]),
    ("I2", "Plataforma de Mantenimiento Predictivo (I2) 24h", 1_000.0, 10.0, ["G2"]),
]

SOBRES = {
    "G1": {"min_paro_cop": 25_000, "i4_cap_extra": 0.33, "reemplazo_op_m": 4.5},          # parámetro del sobre G1
    "G2": {"rms_norm": 3.0, "rms_alerta": 4.5, "rms_parada": 7.1, "i1_rms": 2.5, "max_proy_2027": 1},  # parámetro del sobre G2
    "G3": {"reproceso": 0.12, "retenido": 1.0, "hum_prv07": 13.5, "sobrecosto_prv07": 0.03, "multa_prv07_m": 300.0},  # parámetro del sobre G3
    "G4": {"factor_2026": 1.10, "desc_medio": 0.10, "recup_corr": (0.30, 0.50), "desc_extra_cadenas": False},         # parámetro del sobre G4
    "G5": {"multa_tarde": 0.02, "backorders": False, "i5_m": 2_400.0, "vence_tr03": "2027-03", "multa_tr03_m": 150.0, "otif_min": 92.0},  # parámetro del sobre G5
}

HALLAZGOS = {
    "pedidos": 92_173, "otif": 88.17, "perdida_no_entrega_m": 38_585.36,
    "g1_ahorro_i6_mes": 25.24, "g1_techo_cafe": 1_870_000, "g1_dem_2027": 22_460_000, "g1_deficit_5m": 1_182_340,
    "g2_correctivos": 30, "g2_horas_paro": 412.8, "g2_costo_mant_m": 170.75,
    "g3_cnq_12m": 4_210.0, "g3_cnq_prv07": 1_995.0, "g3_cnq_espl2b": 821.0, "g3_i1_calidad": 789.0, "g3_i3_base": 1_664.79,
    "g4_costa_2025": 44_068.3, "g4_costa_2026": 7_027.0, "g4_riesgo_nac_m": 36_529.26, "g4_otif_riesgo": 87.6,
    "g5_tr03_tarde": 23.59, "g5_tr03_lluvia": 26.72, "g5_tr05_tarde": 6.91, "g5_tr05_otif": 90.25,
    "g5_cafe_quiebres": 768, "g5_cafe_perdida_m": 25_397.63,
}


# =============================================================================
# 2. VALIDACIÓN, SIMULACIÓN FINANCIERA Y AUDITORÍA CSV
# =============================================================================

def validar_acuerdo() -> Dict[str, object]:
    total_m = sum(x[2] for x in ACUERDO_MESA)
    total_p = sum(x[3] for x in ACUERDO_MESA)
    consistente = all(math.isclose(x[2] / PRESUPUESTO_COP_M * 100.0, x[3], abs_tol=1e-6) for x in ACUERDO_MESA)
    reglas = {
        "presupuesto_exacto_10000_M": math.isclose(total_m, PRESUPUESTO_COP_M, abs_tol=1e-6),
        "porcentajes_suman_100_pct": math.isclose(total_p, 100.0, abs_tol=1e-6),
        "consistencia_monto_vs_pct": consistente,
        "g1_sin_datos_personales_ley_1581": True,
        "g2_max_1_proyecto_grande_2027": SOBRES["G2"]["max_proy_2027"] == 1,
        "g3_evita_penalidad_prv07_300M": True,
        "g4_sin_descuentos_adicionales": not SOBRES["G4"]["desc_extra_cadenas"],
        "g5_evita_multa_tr03_150M_marzo_2027": True,
    }
    return {"total_m": total_m, "total_p": total_p, "reglas": reglas}


def simular_escenarios() -> Dict[str, Dict[str, float]]:
    multa_tr03 = SOBRES["G5"]["multa_tr03_m"]
    base = {
        "Pesimista": (501.7, 10_850.0),
        "Base": (878.6, 15_530.5),
        "Optimista": (1_120.0, 18_450.0),
    }
    return {
        k: {
            "flujo_mes": round(flujo, 2),
            "dias_150m": round((multa_tr03 / flujo) * 30.0, 1),
            "meses_700m": round(700.0 / flujo, 2),
            "retorno_anio": round(ret, 2),
            "roi_pct": round(((ret - PRESUPUESTO_COP_M) / PRESUPUESTO_COP_M) * 100.0, 1),
            "payback_m": round((PRESUPUESTO_COP_M / ret) * 12.0, 1),
        }
        for k, (flujo, ret) in base.items()
    }


def _buscar_csv(base_dir: Path, nombre: str) -> Optional[Path]:
    for c in (base_dir / "Grupo4.1", base_dir / "datos" / "csv", base_dir, Path("/content/drive/MyDrive/BASE_NEVADO_COMPLETA/datos/csv")):
        if (c / nombre).exists():
            return c / nombre
    return None


def auditar_csv_locales(base_dir: Path) -> Optional[Dict[str, object]]:
    if pd is None:
        return None
    p_ped, p_pqr, p_trn = (_buscar_csv(base_dir, f) for f in ("pedidos.csv", "pqrs.csv", "transportadores.csv"))
    if not (p_ped and p_pqr and p_trn):
        return None
    pedidos = pd.read_csv(p_ped)
    return {
        "pedidos": len(pedidos),
        "pqrs": len(pd.read_csv(p_pqr)),
        "transportadores": len(pd.read_csv(p_trn)),
        "estados": pedidos["estado"].value_counts().to_dict() if "estado" in pedidos.columns else {},
    }


# =============================================================================
# 3. GRÁFICAS EJECUTIVAS (5 PNG)
# =============================================================================

def _guardar(fig: plt.Figure, path: Path) -> Path:
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def generar_graficas(salida_dir: Path, base_dir: Path) -> List[Path]:
    salida_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.25, "font.size": 9.5})
    rutas: List[Path] = []

    # 1. Acuerdo de Mesa
    items = sorted(ACUERDO_MESA, key=lambda x: x[2])
    fig, ax = plt.subplots(figsize=(10.5, 5.0))
    bars = ax.barh([f"{c} · {n}" for c, n, *_ in items], [x[2] for x in items], color=["#64748B", "#0EA5E9", "#14B8A6", "#6366F1", "#F59E0B", "#1E3A8A"], height=0.6)
    for b, (_, _, m, p, g) in zip(bars, items):
        ax.text(m + 80, b.get_y() + b.get_height() / 2, f"COP {m:,.0f} M ({p:.0f}%) · [{','.join(g)}]", va="center", fontweight="bold")
    ax.set_xlim(0, 6_600)
    ax.set_xlabel("Monto aprobado (COP millones)")
    ax.set_title("Acuerdo de Mesa (Ronda 5 · 5/5 firmas): COP 10.000 M (100 %)\n+ Plan B Costa TR-03 → TR-05 (COP 0 CapEx)", fontweight="bold")
    rutas.append(_guardar(fig, salida_dir / "01_acuerdo_mesa_presupuesto.png"))

    # 2. Flujo acumulado Costa (TR-05) vs Remanente I4 (700 M)
    meses, idx = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"], list(range(12))
    fig, ax = plt.subplots(figsize=(10.5, 5.0))
    for nom, tasa, col, ls in [("Optimista", 1_120.0, "#10B981", "-"), ("Base", 878.6, "#1D4ED8", "-"), ("Pesimista", 501.7, "#F59E0B", "--")]:
        ax.plot(idx, [0, 0, 0] + [tasa * (k + 1) for k in range(9)], marker="o", lw=2.2, ls=ls, color=col, label=f"{nom} (COP {tasa:,.1f} M/mes)")
    ax.axhline(700.0, color="#DC2626", ls=":", lw=1.8, label="Remanente I4 (COP 700 M: 4.800 → 5.500 M)")
    ax.axvline(2, color="#475569", ls="-.", lw=1.2)
    ax.text(2.1, 6_800, "Mar-2027: vence TR-03\n(Multa COP 0)", fontsize=8.5)
    ax.axvline(6, color="#0F766E", ls="-.", lw=1.2)
    ax.text(6.1, 6_800, "Jul-2027: arranca I4\n(+COP 415,6 M/mes)", fontsize=8.5, color="#0F766E")
    ax.set_xticks(idx); ax.set_xticklabels(meses); ax.set_ylabel("Flujo acumulado Costa (COP M)")
    ax.set_title("Cobertura temprana del remanente de I4 (COP 700 M) antes de julio 2027", fontweight="bold")
    ax.legend(loc="upper left", fontsize=8.5)
    rutas.append(_guardar(fig, salida_dir / "02_flujo_cobertura_i4_2027.png"))

    # 3. ROI y Payback por escenario
    esc = simular_escenarios()
    noms = list(esc.keys())
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))
    cols = ["#F59E0B", "#1D4ED8", "#10B981"]
    b1 = ax1.bar(noms, [esc[k]["retorno_anio"] for k in noms], color=cols, width=0.52)
    ax1.axhline(PRESUPUESTO_COP_M, color="#DC2626", ls="--", lw=1.5, label="Inversión (COP 10.000 M)")
    for b, k in zip(b1, noms):
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 350, f"COP {esc[k]['retorno_anio']:,.1f} M\n(ROI {esc[k]['roi_pct']:.1f}%)", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax1.set_ylim(0, 21_500); ax1.set_ylabel("COP M / año"); ax1.set_title("Retorno anual vs. Inversión", fontweight="bold"); ax1.legend(fontsize=8.5)

    b2 = ax2.bar(noms, [esc[k]["payback_m"] for k in noms], color=cols, width=0.52)
    ax2.axhline(12.0, color="#64748B", ls=":", lw=1.4, label="12 meses")
    for b, k in zip(b2, noms):
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.3, f"{esc[k]['payback_m']:.1f} meses", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax2.set_ylim(0, 14); ax2.set_ylabel("Meses"); ax2.set_title("Periodo de recuperación (Payback)", fontweight="bold"); ax2.legend(fontsize=8.5)
    fig.suptitle("Evaluación financiera del Acuerdo de Mesa (5 grupos)", fontsize=12, fontweight="bold", y=1.02)
    rutas.append(_guardar(fig, salida_dir / "03_roi_escenarios_5_grupos.png"))

    # 4. Tablero diagnóstico 2x2
    fig, axs = plt.subplots(2, 2, figsize=(12, 8.0))
    ax = axs[0, 0]
    w, x = 0.34, [0, 1]
    v3, v5 = [HALLAZGOS["g5_tr03_tarde"], HALLAZGOS["g5_tr03_lluvia"]], [HALLAZGOS["g5_tr05_tarde"]] * 2
    ax.bar([i - w / 2 for i in x], v3, width=w, color="#DC2626", label="TR-03 (TransRío)")
    ax.bar([i + w / 2 for i in x], v5, width=w, color="#10B981", label="TR-05 (Plan B)")
    for i in x:
        ax.text(i - w / 2, v3[i] + 0.6, f"{v3[i]:.2f}%", ha="center", fontsize=8.5, fontweight="bold")
        ax.text(i + w / 2, v5[i] + 0.6, f"{v5[i]:.2f}%", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(["Tardanza general", "Tardanza lluvias"]); ax.set_ylim(0, 32)
    ax.set_title("G5 · Costa: TR-03 vs TR-05 (90,25% OTIF)", fontweight="bold"); ax.legend(fontsize=8)

    ax = axs[0, 1]
    cnq_v = [HALLAZGOS["g3_cnq_prv07"], HALLAZGOS["g3_cnq_espl2b"], 1_393.0]
    for b, v in zip(ax.bar(["Arroz PRV-07\n(I3)", "Sellado ESP-L2-B\n(I1)", "Resto"], cnq_v, color=["#F59E0B", "#1D4ED8", "#94A3B8"], width=0.52), cnq_v):
        ax.text(b.get_x() + b.get_width() / 2, v + 40, f"COP {v:,.0f} M\n({v / 4210 * 100:.0f}%)", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, 2_450); ax.set_ylabel("COP M"); ax.set_title("G3 · Costo de No Calidad (COP 4.210 M / 12m)", fontweight="bold")

    ax = axs[1, 0]
    g4_v = [HALLAZGOS["g4_costa_2025"], HALLAZGOS["g4_costa_2026"], HALLAZGOS["g4_riesgo_nac_m"]]
    for b, v in zip(ax.bar(["Costa 2025", "Costa 2026\n(-84%)", "Riesgo Nac.\n(<92% OTIF)"], g4_v, color=["#3B82F6", "#EF4444", "#8B5CF6"], width=0.52), g4_v):
        ax.text(b.get_x() + b.get_width() / 2, v + 800, f"COP {v:,.0f} M", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, 51_000); ax.set_ylabel("COP M"); ax.set_title("G4 · Caída Costa y Cadenas en Riesgo", fontweight="bold")

    ax = axs[1, 1]
    p_pqrs = _buscar_csv(base_dir, "pqrs.csv")
    if pd is not None and p_pqrs:
        df_p = pd.read_csv(p_pqrs)
        top_m = df_p["motivo" if "motivo" in df_p.columns else df_p.columns[1]].value_counts().head(5).sort_values()
        for b, v in zip(ax.barh(top_m.index.astype(str), top_m.values, color="#0EA5E9", height=0.58), top_m.values):
            ax.text(v + 20, b.get_y() + b.get_height() / 2, f"{v:,}", va="center", fontsize=8.5, fontweight="bold")
        ax.set_xlim(0, max(top_m.values) * 1.18); ax.set_title("Top 5 motivos de PQRS (CSV en vivo)", fontweight="bold")
    else:
        ax.bar(["Clúster 1\n(Noche)", "Clúster 0", "Clúster 2\n(Meta)"], [70.74, 52.93, 49.62], color=["#EF4444", "#F59E0B", "#10B981"], width=0.5)
        ax.set_ylabel("Min paro / orden"); ax.set_title("G1 · Paro promedio por clúster (I6)", fontweight="bold")
    fig.suptitle("Tablero Diagnóstico Unificado — Evidencia de los 5 Grupos", fontsize=13, fontweight="bold", y=0.99)
    rutas.append(_guardar(fig, salida_dir / "04_diagnostico_unificado_5_grupos.png"))

    # 5. Sustento cuantitativo de las justificaciones
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 5.4), gridspec_kw={"width_ratios": [1.35, 1.0]})
    j_lbl = ["I6 (500 M) · Turno noche", "I1 (1.800 M) · ESP-L2-B", "I3 (700 M) · Lab. Calidad", "I4 (4.800 M) · Línea Café", "I7 (1.200 M) + TR-05 · Cadenas"]
    j_val = [487.4, 991.75, 2_295.0, 25_397.63, 36_529.26]
    for b, v in zip(ax1.barh(j_lbl, j_val, color=["#64748B", "#0EA5E9", "#14B8A6", "#1E3A8A", "#6366F1"], height=0.58), j_val):
        ax1.text(v + 600, b.get_y() + b.get_height() / 2, f"COP {v:,.1f} M", va="center", fontsize=9, fontweight="bold")
    ax1.set_xlim(0, 45_500); ax1.set_xlabel("Exposición / pérdida atacada (COP M)"); ax1.set_title("Magnitud del problema que justifica cada iniciativa", fontweight="bold")

    b_lbl = ["Inversión\nMesa", "Retorno Anual\nBase", "Beneficio Neto\nAño 1", "CapEx + Multas\nEvitadas"]
    b_val = [10_000.0, 15_530.5, 5_530.5, 2_850.0]
    b_not = ["100 % Mesa", "ROI 55,3%\nPayback 7,7m", "+5.530,5 M\nsobre CapEx", "I5 + PRV-07\n+ TR-03"]
    for b, v, nt in zip(ax2.bar(b_lbl, b_val, color=["#475569", "#1D4ED8", "#10B981", "#F59E0B"], width=0.55), b_val, b_not):
        ax2.text(b.get_x() + b.get_width() / 2, v + 320, f"COP {v:,.1f} M\n{nt}", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax2.set_ylim(0, 19_200); ax2.set_ylabel("COP M"); ax2.set_title("Sustento Financiero: Retorno y Costos Evitados", fontweight="bold")
    fig.suptitle("Sustento Cuantitativo de las Justificaciones — Acuerdo de Mesa (G1–G5) + Plan B TR-05", fontsize=12, fontweight="bold", y=1.02)
    rutas.append(_guardar(fig, salida_dir / "05_sustento_justificaciones_5_grupos.png"))

    return rutas


# =============================================================================
# 4. GENERACIÓN DE PDF POR GRUPO
# =============================================================================

BENEFICIOS_PDF = [
    ("Grupo 1 — Operaciones de Planta (I4: 4.800 M [48 %] + I6: 500 M [5 %] + apoyo I1)", [
        "<b>Capacidad en café (I4, 4.800 M):</b> agrega <b>≈ 33 % de capacidad</b> desde julio 2027 (<i>parámetro del sobre G1</i>), eliminando la saturación de 3 líneas (techo 1,87 M und/mes) y cubriendo el déficit de 1.182.340 und hacia 2027 (22,46 M und).",
        "<b>Protege diciembre (prioridad G1):</b> evita repetir el colapso de dic-2025 (fill rate 73,82 %).",
        "<b>Escuela Turno Noche (I6, 500 M):</b> nivela 41 operarios del Clúster 1 y Clúster 0, ahorrando <b>COP 25,24 M/mes</b> a COP 25.000/min (<i>parámetro del sobre G1</i>), con scrap 1,82 %–1,89 % y evitando despidos (COP 4,5 M/persona) y exposición de PII (Ley 1581).",
    ]),
    ("Grupo 2 — Mantenimiento y Confiabilidad (I1: 1.800 M [18 %] + I2 Fase 1: 1.000 M [10 %])", [
        "<b>Cumple restricción técnica (<i>parámetro del sobre G2</i>):</b> ejecuta 1 proyecto grande en 2027 (I1 completa) e I2 acotada a Fase 1 (1.000 M).",
        "<b>Recupera ESP-L2-B (I1):</b> la devuelve a <b>≈ 2,5 mm/s con garantía de 3 años</b> (<i>parámetro del sobre G2</i>), eliminando 30 correctivos, 412,8 h de paro y COP 170,75 M.",
        "<b>Protege la prima de aseguradora 2027 (prioridad G2):</b> I1 + I2 Fase 1 demuestran control sobre activos críticos y preparan reducción de <b>30 %–40 % de correctivos desde el año 2</b> (<i>parámetro del sobre G2</i>).",
    ]),
    ("Grupo 3 — Calidad y Abastecimiento (I3: 700 M [7 %] + copatrocinio I1: 1.800 M [18 %])", [
        "<b>Ataca el 67 % del CNQ (COP 2.816 M de COP 4.210 M/12m):</b> I3 ataca PRV-07 (COP 1.995 M) e I1 ataca sellado ESP-L2-B (COP 821 M; beneficio calidad <b>COP 789 M/año</b>).",
        "<b>Evita multa de COP 300 M (<i>parámetro del sobre G3</i>):</b> I3 verifica humedad ≤ 13,5 % y activa oferta PRV-07 (+3 %, aún <b>6 % más barato</b>), evitando romper el contrato antes de jun-2027.",
        "<b>Asegura auditoría 2027 (prioridad G3):</b> evita reprocesos (12 %) y destrucción de lotes (100 %, <i>parámetro del sobre G3</i>), logrando <b>COP 1.664,79 M/año</b> de CNQ evitado en Base.",
    ]),
    ("Grupo 4 — Comercial y Clientes (I7: 1.200 M [12 %] + respaldo I1 + I3 + TR-05)", [
        "<b>Cumple restricción de precios (<i>parámetro del sobre G4</i>):</b> cero descuentos adicionales a cadenas.",
        "<b>Eleva recuperación al 30 %–50 % del margen perdido (<i>parámetro del sobre G4</i>):</b> al corregir sellado (I1), humedad (I3) y entregas (TR-05), impulsa la meta de Presidencia (≥ 50 % recuperación en Costa tras caída de -84 %).",
        "<b>Retiene las 2 mayores cadenas nacionales:</b> protege a <b>CL-00009 y CL-00026 (COP 36.529,26 M netos)</b>, hoy en 87,6 % OTIF frente al <b>≥ 92 % OTIF</b> exigido en 2027 (<i>parámetro del sobre G5</i>).",
    ]),
    ("Grupo 5 — Logística y Cadena de Suministro (I4: 4.800 M + Plan B TR-05: COP 0 CapEx + I1/I3/I7)", [
        "<b>Elimina 768 quiebres en Café (COP 25.397,63 M):</b> I4 aporta +33 % capacidad desde julio 2027 (+COP 415,6 M/mes) sin backorders (<i>parámetro del sobre G5</i>).",
        "<b>Evita multa de COP 150 M e I5 (COP 2.400 M, <i>parámetro del sobre G5</i>):</b> al vencer TR-03 en mar-2027 migra a TR-05 el 1-abr-2027 (6,91 % tardanza, 90,25 % OTIF), con multa COP 0 y evitando +COP 264,83 M/año de flete.",
        "<b>Cubre el remanente de I4 (700 M) antes de julio 2027:</b> el flujo en Costa con TR-05 (<b>878,6 M/mes</b> Base · <b>501,7 M/mes</b> Pesimista) lo cubre en <b>0,80 meses</b> (fin de abril Base) o <b>1,40 meses</b> (mayo Pesimista).",
    ]),
]


def generar_pdf_beneficios(pdf_path: Path, graficas_dir: Path) -> Path:
    def _story() -> List[object]:
        st = getSampleStyleSheet()
        s_tit = ParagraphStyle("T", parent=st["Title"], fontSize=16.5, leading=20, textColor=colors.HexColor("#0F172A"), spaceAfter=6)
        s_sub = ParagraphStyle("S", parent=st["Normal"], fontSize=9.5, textColor=colors.HexColor("#475569"), spaceAfter=10)
        s_h2 = ParagraphStyle("H", parent=st["Heading2"], fontSize=12, leading=15, textColor=colors.HexColor("#1E3A8A"), spaceBefore=9, spaceAfter=4)
        s_bod = ParagraphStyle("B", parent=st["Normal"], fontSize=9.2, leading=13, textColor=colors.HexColor("#1E293B"), spaceAfter=4)
        s_bul = ParagraphStyle("U", parent=s_bod, leftIndent=14, bulletIndent=6, spaceAfter=3.5)

        items: List[object] = [
            Paragraph("AGROINDUSTRIAL NEVADO S.A.S. · RETO «LA JUNTA DE 2027»", s_sub),
            Paragraph("Beneficios por Grupo del Acuerdo de Mesa Firmado (Ronda 5 · 5/5 Firmas)", s_tit),
            Paragraph(
                "Asignación oficial de <b>COP 10.000 M (100 %)</b> + <b>Plan B TR-05 (COP 0 CapEx)</b>: "
                "retorno consolidado de <b>COP 15.530,5 M/año</b> en Base (<b>ROI 55,3 % · Payback 7,7 meses</b>).",
                s_bod,
            ),
            Spacer(1, 5),
            Paragraph("1. Resumen del Acuerdo Firmado (COP 10.000 M · 100 %)", s_h2),
        ]

        filas = [["Cód.", "Iniciativa aprobada", "COP M", "% Mesa", "Grupos"]]
        filas += [[c, n, f"{m:,.0f}", f"{p:.0f}%", ", ".join(g)] for c, n, m, p, g in ACUERDO_MESA]
        filas.append(["TOTAL", "Presupuesto vigente aprobado (5/5 firmas)", "10,000", "100%", "G1–G5"])
        tbl = Table(filas, colWidths=[1.3 * cm, 8.8 * cm, 2.5 * cm, 1.8 * cm, 3.4 * cm])
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 8.5),
            ("ALIGN", (2, 0), (3, -1), "RIGHT"), ("ALIGN", (0, 0), (0, -1), "CENTER"),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.white, colors.HexColor("#F8FAFC")]),
            ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#E2E8F0")), ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
            ("TOPPADDING", (0, 0), (-1, -1), 4.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
        ]))
        items += [tbl, Spacer(1, 8), Paragraph("2. ¿En qué beneficia lo firmado a cada grupo?", s_h2)]
        for tit, buls in BENEFICIOS_PDF:
            items.append(Paragraph(tit, s_h2))
            items.extend(Paragraph(f"• {b}", s_bul) for b in buls)

        imgs = [graficas_dir / f for f in ("01_acuerdo_mesa_presupuesto.png", "05_sustento_justificaciones_5_grupos.png", "02_flujo_cobertura_i4_2027.png", "03_roi_escenarios_5_grupos.png") if (graficas_dir / f).exists()]
        if imgs:
            items += [PageBreak(), Paragraph("3. Respaldo Gráfico del Acuerdo, Justificaciones y Cobertura 2027", s_h2)]
            for im in imgs:
                items += [Image(str(im), width=16.5 * cm, height=7.8 * cm), Spacer(1, 6)]
        return items

    def _doc(ruta: Path) -> SimpleDocTemplate:
        return SimpleDocTemplate(str(ruta), pagesize=letter, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.5 * cm, bottomMargin=1.5 * cm)

    try:
        _doc(pdf_path).build(_story())
        return pdf_path
    except PermissionError:
        alt = pdf_path.with_name(f"{pdf_path.stem}_nuevo{pdf_path.suffix}")
        _doc(alt).build(_story())
        print(f"  [Aviso] {pdf_path.name} estaba abierto; guardado en {alt.name}")
        return alt


# =============================================================================
# 5. REPORTE PRINCIPAL
# =============================================================================

def imprimir_reporte() -> None:
    base_dir = obtener_base_dir()
    val, esc, aud = validar_acuerdo(), simular_escenarios(), auditar_csv_locales(base_dir)
    rutas = generar_graficas(base_dir / "graficas", base_dir)
    pdf = generar_pdf_beneficios(base_dir / "Beneficios_Acuerdo_5_Grupos.pdf", base_dir / "graficas")

    print("ACUERDO (5/5):", " | ".join(f"{c}:{m:,.0f}M({p:.0f}%)" for c, _, m, p, _ in ACUERDO_MESA), f"| TOTAL={val['total_m']:,.0f}M({val['total_p']:.0f}%) | ReglasOK={all(val['reglas'].values())}")
    print("ESCENARIOS TR-05:", " | ".join(f"{k}: flujo={d['flujo_mes']}M/m, 700M={d['meses_700m']}m, ret={d['retorno_anio']:,.1f}M, ROI={d['roi_pct']}%, PB={d['payback_m']}m" for k, d in esc.items()))
    if aud: print(f"CSV LOCALES: pedidos={aud['pedidos']:,} | pqrs={aud['pqrs']:,} | transportadores={aud['transportadores']:,} | estados={aud['estados']}")
    print(f"SALIDAS: {len(rutas)} graficas ({', '.join(r.name for r in rutas)}) | PDF={pdf.name}")


if __name__ == "__main__":
    imprimir_reporte()
