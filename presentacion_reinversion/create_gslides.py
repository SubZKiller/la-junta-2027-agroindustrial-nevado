import json
import os
import re
import shutil
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
GSLIDES_EXE = shutil.which("gslides") or "gslides"


def run_gslides(args):
    cmd = [GSLIDES_EXE] + args
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")
    return res.stdout.strip()


def run_gslides_json(args):
    out = run_gslides(args + ["--json"])
    return json.loads(out)


def add_tb(pres_id, slide_id, text, x, y, w, h, size=12, bold=False, color="#0F172A", align="left"):
    args = [
        "mutate", "add-textbox", pres_id,
        "--slide", slide_id,
        "--text", text,
        "--x", str(x), "--y", str(y),
        "--width", str(w), "--height", str(h),
        "--font-size", str(size),
        "--color", color,
        "--alignment", align,
    ]
    if bold:
        args.append("--bold")
    run_gslides(args)


def main():
    if len(sys.argv) > 1:
        pres_id = sys.argv[1]
    else:
        out = run_gslides(["mutate", "create", "--title", "Plan de Reinversion Mensual 2027 - Agroindustrial Nevado"])
        m = re.search(r"ID:\s*([A-Za-z0-9_-]+)", out)
        if not m:
            raise RuntimeError(f"Could not parse presentation ID from: {out}")
        pres_id = m.group(1)
    print(f"Using presentation: {pres_id}")

    slides_info = run_gslides_json(["readonly", "list-slides", pres_id])
    # list-slides may return dict or list
    if isinstance(slides_info, dict) and "slides" in slides_info:
        slide_ids = [s["objectId"] for s in slides_info["slides"]]
    elif isinstance(slides_info, list):
        slide_ids = [s["objectId"] for s in slides_info]
    else:
        raise RuntimeError(f"Unexpected list-slides output: {slides_info}")

    while len(slide_ids) < 7:
        run_gslides(["mutate", "add-slide", pres_id])
        slides_info = run_gslides_json(["readonly", "list-slides", pres_id])
        slide_ids = [s["objectId"] for s in (slides_info["slides"] if isinstance(slides_info, dict) else slides_info)]

    print("Slide IDs:", slide_ids)

    # --- SLIDE 1: PORTADA ---
    s1 = slide_ids[0]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s1, "--color", "#0F2744"])
    add_tb(pres_id, s1, "AGROINDUSTRIAL NEVADO S.A.S. · LA JUNTA DE 2027", 45, 45, 630, 25, size=11, bold=True, color="#93C5FD")
    add_tb(pres_id, s1, "Plan de Reinversión Mensual 2027", 45, 75, 630, 50, size=28, bold=True, color="#FFFFFF")
    add_tb(pres_id, s1, "Cómo completar los $700 M faltantes de la línea de café (I4) antes de julio y reinvertir el flujo mensual con control estricto de caja.", 45, 132, 630, 45, size=13, color="#E2E8F0")

    add_tb(pres_id, s1, "PRESUPUESTO INICIAL\n$10.000 M\nAcuerdo 5/5 + Plan B TR-05 ($0 CapEx)", 45, 215, 200, 115, size=12, bold=True, color="#FFFFFF")
    add_tb(pres_id, s1, "PRIORIDAD #1 · ABRIL\n$700 M\nCompleta I4 a $5.500 M antes de julio", 260, 215, 200, 115, size=12, bold=True, color="#FDE68A")
    add_tb(pres_id, s1, "REINVERSIÓN BASE (50 %)\n$4.153,69 M\n+$4.153,69 M retenidos en Tesorería", 475, 215, 205, 115, size=12, bold=True, color="#99F6E4")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s1, "--text",
        "Buenos días a La Junta. Presento el Plan de Reinversión Mensual 2027 para completar los 700 millones faltantes de I4 antes de julio y reinvertir el flujo mensual con control estricto de caja. En Base cubrimos I4 en abril y generamos 4.153,69 M para reinversión y 4.153,69 M para Tesorería."])

    # --- SLIDE 2: REGLA DE CIERRE MENSUAL ---
    s2 = slide_ids[1]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s2, "--color", "#F8FAFC"])
    add_tb(pres_id, s2, "Cómo funciona la regla de cierre mensual", 35, 20, 650, 35, size=20, bold=True, color="#0F2744")
    add_tb(pres_id, s2, "Cuatro candados financieros para no gastar dinero que aún no ha entrado a caja (2 / 7)", 35, 52, 650, 22, size=11, color="#475569")

    add_tb(pres_id, s2, "1. CAJA REAL PRIMERO\nFinanzas concilia cobros y ahorros efectivos cada mes. Si el efectivo libre baja frente a la proyección, reduce el desembolso automáticamente.", 35, 95, 315, 125, size=12, color="#0F172A")
    add_tb(pres_id, s2, "2. PRIORIDAD ABSOLUTA: I4 ($700 M)\nDesde abril se separa primero el flujo neto de la Costa para completar los $5.500 M de la línea de café antes de su arranque en julio.", 370, 95, 315, 125, size=12, color="#0F172A")
    add_tb(pres_id, s2, "3. POLÍTICA DE REINVERSIÓN (25 / 50 / 60 %)\nCubierta I4, se reinvierte 25 % en Pesimista (tope $150 M), 50 % en Base y 60 % en Positivo. El resto permanece en Tesorería.", 35, 235, 315, 125, size=12, color="#0F172A")
    add_tb(pres_id, s2, "4. GATILLOS DE CONTROL\nSi el flujo de Costa cae del umbral ($501,7 / $878,6 / $1.120 M), baja de escenario de inmediato. Subir exige 2 cierres consecutivos.", 370, 235, 315, 125, size=12, color="#0F172A")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s2, "--text",
        "Operamos con cuatro candados: 1) solo caja conciliada, 2) prioridad absoluta a los 700 M de I4 desde abril, 3) reinversión del 25 % / 50 % / 60 % tras cubrir I4, y 4) descenso inmediato si cae el flujo pero dos cierres consecutivos para subir."])

    # --- SLIDE 3: ESCENARIO BASE MES A MES ---
    s3 = slide_ids[2]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s3, "--color", "#F8FAFC"])
    add_tb(pres_id, s3, "Escenario Base: I4 se cubre en abril y abre reinversión", 35, 20, 650, 35, size=20, bold=True, color="#0F2744")
    add_tb(pres_id, s3, "Flujo Costa desde abril ($878,60 M/mes) + ahorros verificados · Total identificado: $9.007,38 M (3 / 7)", 35, 52, 650, 22, size=11, color="#475569")
    run_gslides(["mutate", "insert-image-from-file", pres_id, "--slide", s3, "--file", os.path.join(CHARTS_DIR, "base_mensual.png"), "--x", "25", "--y", "85", "--width", "445", "--height", "245"])

    add_tb(pres_id, s3, "ENE – MAR 2027: $0\nSe fija línea base y se ejecuta el CapEx inicial de $10.000 M.", 485, 90, 205, 75, size=11, color="#334155")
    add_tb(pres_id, s3, "ABRIL: $700 M I4 CUBIERTA\nCosta ($878,60 M) cubre el 100 % de I4 y libera $150,41 M para reinvertir.", 485, 175, 205, 85, size=11, bold=True, color="#92400E")
    add_tb(pres_id, s3, "MAY – DIC: $500,41 M/MES\nMitad a reinversión ($4.153,69 M/año) y mitad a Tesorería ($4.153,69 M/año).", 485, 270, 205, 85, size=11, color="#0F766E")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s3, "--text",
        "En Base: enero a marzo $0; en abril entran 1.000,82 M (878,60 M de Costa + ahorros), se cubren los 700 M de I4 en un solo mes y quedan 150,41 M para reinvertir y 150,41 M en caja. De mayo a diciembre son 500,41 M/mes a reinversión y 500,41 M/mes a Tesorería."])

    # --- SLIDE 4: LÍNEA DE TIEMPO Y BIFURCACIONES ---
    s4 = slide_ids[3]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s4, "--color", "#F8FAFC"])
    add_tb(pres_id, s4, "Línea de tiempo 2027 y bifurcaciones mes a mes", 35, 18, 650, 32, size=20, bold=True, color="#0F2744")
    add_tb(pres_id, s4, "Ruta Base/Positivo arriba y decisiones automáticas abajo si cambia el flujo o el OTIF (4 / 7)", 35, 48, 650, 20, size=11, color="#475569")
    run_gslides(["mutate", "insert-image-from-file", pres_id, "--slide", s4, "--file", os.path.join(CHARTS_DIR, "linea_tiempo_bifurcaciones.png"), "--x", "25", "--y", "72", "--width", "670", "--height", "245"])
    add_tb(pres_id, s4, "Regla clave: En Pesimista ($501,70 M/mes Costa), I4 cierra en mayo y el tope de $150 M se agota en junio (Jul–Dic va 100 % a Tesorería: $4.034,18 M).", 35, 330, 650, 45, size=11, bold=True, color="#0F2744")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s4, "--text",
        "Arriba vemos la ruta Base/Positivo de enero a diciembre. Abajo están las bifurcaciones: si en abril Costa queda entre 501,7 y 699,9 M, activamos Pesimista, cerramos I4 en mayo y agotamos el tope de 150 M en junio. En Jul-Dic, si OTIF baja de 92 %, Logística frena volumen y corrige entregas; si falta evidencia, el cupo vuelve a Tesorería."])

    # --- SLIDE 5: COMPARATIVO 3 ESCENARIOS ---
    s5 = slide_ids[4]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s5, "--color", "#F8FAFC"])
    add_tb(pres_id, s5, "Comparativo anual: Pesimista, Base y Positivo", 35, 20, 650, 35, size=20, bold=True, color="#0F2744")
    add_tb(pres_id, s5, "Incluso en el peor escenario I4 queda cubierta en mayo y Tesorería retiene más de $4.000 M (5 / 7)", 35, 52, 650, 22, size=11, color="#475569")
    run_gslides(["mutate", "insert-image-from-file", pres_id, "--slide", s5, "--file", os.path.join(CHARTS_DIR, "escenarios.png"), "--x", "25", "--y", "85", "--width", "405", "--height", "225"])

    add_tb(pres_id, s5,
        "PESIMISTA (25 % · tope $150 M)\n• Flujo: $4.884,18 M | I4: Abr–May ($700 M)\n• Reinv.: $150,00 M | Tesorería: $4.034,18 M\n\n"
        "BASE (50 %)\n• Flujo: $9.007,38 M | I4: Abril ($700 M)\n• Reinv.: $4.153,69 M | Tesorería: $4.153,69 M\n\n"
        "POSITIVO (60 %)\n• Flujo: $11.646,13 M | I4: Abril ($700 M)\n• Reinv.: $6.495,06 M | Tesorería: $4.451,07 M",
        445, 85, 250, 275, size=11, color="#0F172A")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s5, "--text",
        "En los tres escenarios cubrimos I4 antes de julio: en Pesimista entre abril y mayo, con tope de 150 M de reinversión y 4.034,18 M a Tesorería; en Base 4.153,69 M a reinversión y 4.153,69 M a caja; en Positivo 6.495,06 M a reinversión y 4.451,07 M a caja."])

    # --- SLIDE 6: REPARTO POR ÁREA ---
    s6 = slide_ids[5]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s6, "--color", "#F8FAFC"])
    add_tb(pres_id, s6, "¿En qué se reinvierte? Reparto por área (29 / 28 / 7 / 12 / 24 %)", 35, 20, 650, 35, size=19, bold=True, color="#0F2744")
    add_tb(pres_id, s6, "El 48 % compartido de I4 se divide por mitades (24 % G1 y 24 % G5) para financiar prioridades (6 / 7)", 35, 52, 650, 22, size=11, color="#475569")

    add_tb(pres_id, s6,
        "• G1 Operaciones (29 % · $1.204,58 M Base / $1.883,58 M Pos.): Fallas de arranque de I4, tutorías turno noche y pico de diciembre.\n\n"
        "• G2 Mantenimiento (28 % · $1.162,99 M Base / $1.818,66 M Pos.): Repuestos críticos, sensores y pre-fondeo de I2 Fase 2 ($2.200 M) para 2028.\n\n"
        "• G3 Calidad (7 % · $290,77 M Base / $454,62 M Pos.): Muestreo de lotes rechazados y pruebas a proveedores reincidentes (PRV-07).\n\n"
        "• G4 Comercial (12 % · $498,45 M Base / $779,40 M Pos.): Seguimiento a 180 días de cuentas con margen positivo, sin descuentos extra.\n\n"
        "• G5 Logística (24 % · $996,90 M Base / $1.558,80 M Pos.): Cupos por cadena; si alguna cae < 92 % OTIF, corrige entregas antes de ampliar.",
        35, 88, 650, 240, size=11.5, color="#0F172A")
    add_tb(pres_id, s6, "Pesimista ($150 M tope): G1 $43,50 M · G2 $42,00 M · G3 $10,50 M · G4 $18,00 M · G5 $36,00 M. Sin evidencia, el cupo vuelve a Tesorería.", 35, 340, 650, 35, size=10.5, color="#475569")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s6, "--text",
        "Reparto por área: G1 29 % para estabilizar I4 y turno noche; G2 28 % para pre-fondear la Fase 2 de I2 en 2028; G3 7 % para control de proveedores; G4 12 % para recompras sin descuentos; G5 24 % condicionado a mantener OTIF >= 92 %. Sin evidencia, el cupo vuelve a Tesorería."])

    # --- SLIDE 7: CONCILIACIÓN Y 3 DECISIONES ---
    s7 = slide_ids[6]
    run_gslides(["mutate", "set-background", pres_id, "--slide", s7, "--color", "#F8FAFC"])
    add_tb(pres_id, s7, "Conciliación financiera y 3 aprobaciones solicitadas", 35, 20, 650, 35, size=20, bold=True, color="#0F2744")
    add_tb(pres_id, s7, "Por qué el plan de caja es más conservador que el caso anual y qué aprueba La Junta hoy (7 / 7)", 35, 52, 650, 22, size=11, color="#475569")

    add_tb(pres_id, s7,
        "CONCILIACIÓN CONSERVADORA\n$9.007,38 M vs. $15.530,50 M (Base)\n\n"
        "• No suma los $415,60 M/mes de café desde julio ni los $789 M/año de sellado para evitar doble conteo.\n\n"
        "• No cuenta multas evitadas ($450 M) ni CapEx descartado ($2.400 M de I5) como efectivo líquido.",
        35, 95, 315, 250, size=12, color="#0F172A")

    add_tb(pres_id, s7,
        "3 APROBACIONES SOLICITADAS\n\n"
        "1. Cierre de I4 ($700 M): Autorizar reserva desde abril sobre los $4.800 M firmados.\n\n"
        "2. Regla 25 / 50 / 60 %: Bajada inmediata si cae el flujo y 2 cierres seguidos para subir.\n\n"
        "3. Reparto 29 / 28 / 7 / 12 / 24 %: Dividir el 48 % de I4 por mitades entre G1 y G5.",
        370, 95, 315, 250, size=12, color="#0F2744")
    run_gslides(["mutate", "set-notes", pres_id, "--slide", s7, "--text",
        "Por prudencia contable solo calendarizamos 9.007,38 M en Base sin doble conteo ni multas como efectivo. Solicitamos 3 aprobaciones: 1) reservar 700 M para I4 desde abril, 2) regla 25/50/60 % con gatillos, y 3) reparto 29/28/7/12/24 %."])

    # Share publicly (anyone with link can view)
    share_res = run_gslides(["mutate", "share", pres_id, "--type", "anyone", "--role", "reader"])
    print("Share result:", share_res)
    print(f"URL: https://docs.google.com/presentation/d/{pres_id}/edit?usp=sharing")


if __name__ == "__main__":
    main()
