# Anexo 29 — Mercancías que NO pueden Destinarse a Determinados Regímenes Aduaneros (RGCE 2026)

> **Pendiente de integrar:** el cuerpo de este resumen describe la versión base y no integra las Resoluciones de Modificaciones 3ª (DOF 23-11-2026) a las RGCE 2026. Sus cambios principales están en «Cambios publicados después de la versión base», al final. Consulta las notas en [RGCE y anexos (SIDOF)](https://jccontrerasg08-cpu.github.io/wiki-comercio-exterior-mx/catalog/mexico/rgce/) antes de usarlo.

**URL oficial (texto original):** https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rgce/anexos/Anexo29delasRGCEpara2026.pdf
**1ra Modificación (20-05-2026):** https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rgce/anexos/1ra_modificacionAnexo29delasRGCEpara2026.pdf
**Compilado con 1ra Modificación:** https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rgce/compiladas/CompiladoAnexo29_1raRMRGCE2026.pdf
**Versión anticipada 2da Modificación:** https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rgce/anticipadas/Anexo29SegundaAnticipada1aRMRGCE2026.pdf (23-04-2026)
**Portal de actualizaciones:** https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/normatividad_rmf_rgce2026.html
**Fundamento:** Arts. 108 último párrafo, 123, 135 y 135-B de la Ley Aduanera; reglas 4.3.4., 4.5.9., 4.7.2. y 4.8.4. de las RGCE 2026

## Cómo actualizar
1. Descargar el **Compilado más reciente** desde la URL de compilado (ya incorpora la 1ra Modificación de mayo 2026).
2. Verificar versiones anticipadas de modificaciones posteriores.
3. Anotar si se agregan nuevas fracciones o secciones (la 1ra Modificación 2026 añadió la Sección F.II para depósito fiscal).

## Régimenes que cubre el Anexo 29
Las mercancías listadas NO pueden destinarse a **ninguno** de estos cuatro regímenes:
- **F.I** → Importación temporal IMMEX (elaboración, transformación o reparación)
- **F.II** → Depósito fiscal *(sección añadida en la 1ra Modificación DOF 20-05-2026)*
- **F.III** → Elaboración, transformación o reparación en recinto fiscalizado
- **F.IV** → Recinto Fiscalizado Estratégico (RFE)

## Contenido — Mercancías excluidas (texto oficial DOF 29-12-2025 + 1ra Modificación 20-05-2026)

### Sección F.I — Excluidas de importación temporal IMMEX, ETR en recinto fiscalizado y RFE

**Petrolíferos (las fracciones incluidas son, entre otras):**

| Fracción / NICO | Descripción |
|---|---|
| 2710.12.01 | Gasolinas con octanaje < 87 |
| 2710.12.02 | Las demás gasolinas |
| 2710.12.03 | Gasolina para aviones |
| 2710.19.01 | Turbosina y querosenos |
| 2710.19.11 | Gasóleo (diésel) con bajo contenido de azufre |
| 2710.19.12 | Los demás gasóleos |
| 2710.19.99 | Los demás aceites pesados (fuel oil / combustóleo) |
| 2711.11.01 | Gas natural licuado |
| 2711.12.01 | Propano licuado |
| 2711.13.01 | Butano licuado |
| 2711.19.01 | Butano y propano mezclados, licuados |
| 2711.21.01 | Gas natural en estado gaseoso |
| 2713.11.01 | Coque de petróleo sin calcinar |
| 2713.12.01 | Coque de petróleo calcinado |
| 2714.10.01 | Pizarras y arenas bituminosas |
| 2714.90.99 | Los demás asfaltos y betunes |
| (y demás fracciones de petrolíferos listadas en el Anexo 29) | |

**Base legal:** Art. 108, último párrafo LA (IMMEX), art. 135 LA (ETR en recinto fiscalizado), art. 135-B LA (RFE) — todos excluyen expresamente los petrolíferos.

### Sección F.II — Excluidas adicionalmente del régimen de depósito fiscal *(añadida en la 1ra Modificación DOF 20-05-2026)*

| Fracción / NICO | Descripción | Razón |
|---|---|---|
| 3811.21.07 | Aditivos para aceites lubricantes cuando se presenten **a granel** | Riesgo de adulteración y dificultad de control volumétrico en almacenes de depósito fiscal ordinarios |

> **Nota:** Esta fue la única adición de la 1ra Modificación al Anexo 29 (DOF 20-05-2026). La versión anticipada de la 2da Modificación (23-04-2026) podría añadir más fracciones — verificar el compilado cuando se publique en el DOF.

## Árbol de decisión para el chatbot

```
Usuario quiere destinar mercancías a un régimen especial:
    ↓
Identificar fracción arancelaria / NICO
    ↓
¿Es petrolífero (Caps. 2710, 2711, 2713, 2714)?
    SÍ → BLOQUEADO por Ley (arts. 108, 135, 135-B LA)
         No procede ninguno de los cuatro regímenes.
         Solo importación definitiva.
    ↓
NO es petrolífero → Verificar en el texto vigente del Anexo 29
(Compilado en la URL de compilado arriba)
    ↓
¿Aparece en la Sección F.I?
    SÍ → No puede ir a IMMEX temporal, ETR en recinto ni RFE
         Solo depósito fiscal o importación definitiva
    ↓
¿Aparece en la Sección F.II?
    SÍ → Tampoco puede ir a depósito fiscal
         Solo importación definitiva
    ↓
NO aparece en ninguna sección → Puede destinarse al régimen solicitado
(verificar también el Anexo 18 para depósito fiscal y los Anexos 9/27 para contribuciones)
```

## Historial de modificaciones al Anexo 29

| Fecha | Instrumento | Cambio principal |
|---|---|---|
| 27-12-2025 | RGCE 2026 (texto original) | Publicación inicial — lista de petrolíferos en Sección F.I |
| 20-05-2026 | 1ra Modificación RGCE 2026 | Adición de Sección F.II: fracción 3811.21.07 (aditivos lubricantes a granel) excluida del depósito fiscal |
| Pendiente DOF | 2da Modificación RGCE 2026 | Ver versión anticipada del 23-04-2026 — posibles adiciones adicionales |

## Cambios publicados después de la versión base

Resumen tomado del texto de cada resolución en el DOF. El resto de la página sigue describiendo la versión base; ante cualquier diferencia manda el DOF. Pendiente de revisión legal.

- **Segunda Modificación** ([3ª Resolución, DOF 23-11-2026](https://dof.gob.mx/nota_detalle.php?codigo=5804604&fecha=23/11/2026), en vigor el 24-11-2026): publica de nuevo el título del anexo y el encabezado de su fracción I, que nombran cuatro regímenes: importación temporal para elaboración, transformación o reparación en programas de maquila o de exportación; depósito fiscal; elaboración, transformación o reparación en recinto fiscalizado; y recinto fiscalizado estratégico. Las fracciones II y III quedan igual. La lista de fracciones de la fracción I se publica como tabla en el DOF; revísala ahí antes de usarla.
