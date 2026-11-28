# Reto «La Junta de 2027» — Agroindustrial Nevado S.A.S.

Repositorio unificado de los **5 grupos** (Operaciones, Mantenimiento, Calidad y Abastecimiento, Comercial y Logística) con el Acuerdo de Mesa firmado (Ronda 5 · 5/5 firmas), los guiones individuales por expositor, la presentación ejecutiva, el plan de reinversión mensual 2027 y el soporte analítico.

---

## Estructura del repositorio

- **`guiones_expositores/`** — Guiones en Markdown para cada expositor (6 expositores en total; **Grupo 4 cuenta con 2 expositores**):
  1. [01_G1_Operaciones_de_Planta.md](guiones_expositores/01_G1_Operaciones_de_Planta.md) — **Grupo 1:** Operaciones de Planta (`I4` + `I6`) · **Turno 4**
  2. [02_G2_Mantenimiento_y_Confiabilidad.md](guiones_expositores/02_G2_Mantenimiento_y_Confiabilidad.md) — **Grupo 2:** Mantenimiento y Confiabilidad (`I1` + `I2` Fase 1) · **Turno 5**
  3. [03_G3_Calidad_y_Abastecimiento.md](guiones_expositores/03_G3_Calidad_y_Abastecimiento.md) — **Grupo 3:** Calidad y Abastecimiento (`I3` + apoyo `I1`) · **Turno 6**
  4. [04_G4_Comercial_Expositor_1_Diagnostico_y_Cadenas.md](guiones_expositores/04_G4_Comercial_Expositor_1_Diagnostico_y_Cadenas.md) — **Grupo 4 (Expositor 1):** Diagnóstico Costa y retención de grandes cadenas (`I7`) · **Turno 2**
  5. [05_G4_Comercial_Expositor_2_Recuperacion_y_Reinversion.md](guiones_expositores/05_G4_Comercial_Expositor_2_Recuperacion_y_Reinversion.md) — **Grupo 4 (Expositor 2):** Recuperación de margen y ejecución sin descuentos (`I7` + reinversión) · **Turno 3**
  6. [06_G5_Logistica_y_Cierre_Financiero.md](guiones_expositores/06_G5_Logistica_y_Cierre_Financiero.md) — **Grupo 5:** Logística, Plan B `TR-05`, cobertura de `I4`, reinversión mensual y cierre financiero · **Turno 1 (Apertura) y Turno 7 (Cierre)**

### Orden de intervención por Diapositiva (10–12 min)

| Turno | Expositor | Diapositiva(s) donde habla | Qué cubre |
| :---: | :--- | :--- | :--- |
| **1** | **Grupo 5 (Apertura)** | **Diapositiva 1** (Portada) | Saludo, acuerdo `5/5`, `COP 10.000 M` + Plan B `TR-05`, `ROI 55,3 %` |
| **2** | **Grupo 4 · Expositor 1** | **Diapositiva 2** (Costa y Cadenas) y **Diapositiva 3** (`I7` en el Acuerdo) | Deterioro Costa, riesgo en `CL-00009` / `CL-00026` (`87,6 %` vs `≥ 92 %` OTIF) y rol de `I7` sin descuentos |
| **3** | **Grupo 4 · Expositor 2** | **Diapositiva 4** (bloque `I7 + TR-05`) y **Diapositiva 6** (bloque G4) | Recuperación `30 %–50 %` de margen al corregir causa raíz, meta Costa y reinversión `12 %` |
| **4** | **Grupo 1 (Operaciones)** | **Diapositiva 2** (bloque Café), **Diapositiva 3** (`I4` / `I6`) y **Diapositiva 6** (bloque G1) | Saturación de líneas (`83,4 %`), `+33 %` capacidad con `I4`, escuela turno noche (`I6`) y Ley 1581 |
| **5** | **Grupo 2 (Mantenimiento)** | **Diapositiva 4** (bloque `I1`) y **Diapositiva 6** (bloque G2) | `ESP-L2-B` a `≈ 2,5 mm/s` (`I1`), `I2` Fase 1 (1 proyecto grande 2027), aseguradora y fondeo 2028 |
| **6** | **Grupo 3 (Calidad)** | **Diapositiva 4** (bloque `I3`) y **Diapositiva 6** (bloque G3) | `67 %` del CNQ (`I3 + I1`), `PRV-07` (`≤ 13,5 %` humedad, evita multa `COP 300 M`) y auditoría 2027 |
| **7** | **Grupo 5 (Cierre)** | **Diapositiva 5**, **Diapositiva 7** y **Diapositiva 8** | Plan B `TR-05` (`COP 0` CapEx, evita multa `150 M` e `I5`), cierre `I4` (`700 M`), reinversión mensual y ROI |
- **`documentos/`**
  - `Acuerdo_de_Mesa.pdf` — Acta firmada (Ronda 5 · 5/5 firmas · `COP 10.000 M`)
  - `Beneficios_Acuerdo_5_Grupos.pdf` — Resumen ejecutivo de beneficios por grupo
  - `Guion_Presentacion_La_Junta_2027.md` — Guion maestro de las 8 diapositivas
  - `Presentacion_La_Junta_2027_5_Grupos.pptx` — Presentación unificada para La Junta
  - `Plan_de_reinversion_mensual_2027.docx` — Plan mensual de cierre de `I4` (`COP 700 M`) y reinversión (`25 % / 50 % / 60 %`)
- **`graficas/`** — Visualizaciones de respaldo del acuerdo, cobertura de `I4`, ROI y diagnóstico
- **`Junta2027_Unificado_Colab.ipynb`** y **`codigo.py`** — Modelo analítico reproducible (cumplimiento **Ley 1581 de 2012**, sin PII)

---

## Resumen ejecutivo del Acuerdo (COP 10.000 M + Plan B TR-05)

| Código | Iniciativa | Monto (COP M) | % Mesa | Grupos |
| :---: | :--- | :---: | :---: | :--- |
| **I4** | Nueva línea de café operación costa | `4.800` | `48 %` | G1, G5 |
| **I1** | Reparación mayor y modernización `ESP-L2-B` | `1.800` | `18 %` | G2, G3, G4, G5 |
| **I7** | CRM y programa de recuperación de cadena | `1.200` | `12 %` | G4, G5 |
| **I2** | Plataforma de Mantenimiento Predictivo (Fase 1 · 24h) | `1.000` | `10 %` | G2 |
| **I3** | Laboratorio de recepción y desarrollo de proveedores | `700` | `7 %` | G3, G5 |
| **I6** | Formación y retención del turno noche | `500` | `5 %` | G1 |
| **Plan B** | Migración `TR-03 → TR-05` (desde 1-abr-2027) | `0` CapEx | `0 %` | G5 (apoyo G4) |
| **TOTAL** | **Presupuesto vigente aprobado (5/5 firmas)** | **`10.000`** | **`100 %`** | **G1–G5** |

### Indicadores consolidados y reinversión 2027

- **Retorno anual del caso (Base):** `COP 15.530,5 M/año` (**ROI `55,3 %`** · Payback **`7,7 meses`**)
  - Pesimista: `COP 10.850,0 M/año` (`ROI 8,5 %`, `11,1 meses`)
  - Optimista: `COP 18.450,0 M/año` (`ROI 84,5 %`, `6,5 meses`)
- **Costos y CapEx evitados:** `COP 2.850 M` (`I5` por `2.400 M` + multa `PRV-07` `300 M` + multa `TR-03` `150 M`).
- **Cierre de `I4` (`COP 700 M` faltantes hasta `5.500 M`):** Se cubre con el flujo de la Costa desde abril (`878,60 M/mes` Base → cubierto en **abril**; `501,70 M/mes` Pesimista → cubierto entre **abril y mayo**), dos meses antes de que `I4` arranque en julio.
- **Reinversión mensual posterior (`G1 29 %`, `G2 28 %`, `G3 7 %`, `G4 12 %`, `G5 24 %`):**
  - Pesimista (`25 %`, tope `150 M`): `COP 150,00 M` reinvertidos (`COP 4.034,18 M` retenidos en Tesorería).
  - Base (`50 %`): `COP 4.153,69 M` reinvertidos (`COP 4.153,69 M` retenidos).
  - Positivo (`60 %`): `COP 6.495,06 M` reinvertidos (`COP 4.451,07 M` retenidos).
