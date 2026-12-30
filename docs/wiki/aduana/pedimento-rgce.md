---
title: "Pedimento y RGCE"
description: "Pedimento y RGCE 2026: declaración electrónica, Anexo 22, documentos e identificadores para el despacho aduanero mexicano."
---

# Pedimento y RGCE

## Qué es

El pedimento es la declaración aduanera electrónica. Las RGCE (Reglas Generales de Comercio Exterior) y anexos dicen cómo llenarlo, plazos, garantías y procedimientos del SAT/ANAM.

La agencia aduanal privada (patente, arts. 54, 159 y 167-D de la Ley Aduanera) no es la ANAM. Este repo documenta esas reglas. No arma un directorio de despachadores ni un ranking de "cómo elegir" agente.

## Cómo aplica en México

Agente aduanal o apoderado transmite el pedimento con fracción, valor, origen, RRNA y régimen (definitivo, temporal IMMEX, depósito, tránsito, RFE). Las RGCE cambian cada año y por modificaciones. El Anexo 22 es el instructivo del pedimento. Catálogo de regímenes: corpus `data/corpus/ley-aduanera.md` art. 90.

## Fuentes oficiales

Vigente 2026 (anexos 1–30 en SIDOF):

- [RGCE 2026 y Anexo 13](https://sidof.segob.gob.mx/notas/5777199)
- [Anexo 1](https://sidof.segob.gob.mx/notas/5777997) (SIDOF pide descargar el archivo)
- [Anexo 2](https://sidof.segob.gob.mx/notas/5778101) (SIDOF pide descargar el archivo)
- [Anexos 3–12 y 14–20](https://sidof.segob.gob.mx/notas/5778241)
- [Anexos 21–30, incluye Anexo 22](https://sidof.segob.gob.mx/notas/5778300)
- [1ª modificación RGCE 2026](https://sidof.segob.gob.mx/notas/5787425)
- [Anexos 5, 22 y 29 de esa 1ª modificación](https://sidof.segob.gob.mx/notas/5787982)
- [2ª modificación RGCE 2026 y anexos 1, 2 y 22](https://sidof.segob.gob.mx/notas/5799243) (DOF 22-09-2026)
- [3ª modificación RGCE 2026 y anexos 1, 18, 21, 22 y 29](https://sidof.segob.gob.mx/notas/5804604) (DOF 23-11-2026)
- [4ª modificación RGCE 2026 y Anexo 2](https://sidof.segob.gob.mx/notas/5806775) (DOF 07-12-2026)
- [ANAM](https://anam.gob.mx/)

### Qué cambió para el pedimento después del 15-08-2026

Según el texto de cada resolución en el DOF (no es una interpretación jurídica):

- El Anexo 22 tuvo su 2ª modificación en la 2ª resolución y su 3ª modificación en la 3ª resolución. El resumen local `data/corpus/anexo-22.md` todavía no las incorpora.
- La 3ª resolución adiciona la regla 3.1.43.: el mecanismo de selección automatizado se activa con el modelo M1.12 "Aviso de Cruce (AVC)" del Anexo 1, solo en las operaciones que la ANAM dé a conocer en su portal (Transitorio Tercero).
- La 2ª y la 3ª resoluciones reforman el Transitorio Décimo Primero de las RGCE 2026, que fija desde cuándo debe transmitirse la manifestación de valor según el régimen.

Lista 2025 y huecos de iframe: `docs/catalog/mexico/rgce.md`. Catálogo: `docs/catalog/catalog.md`. Resumen operativo Anexo 22 (no sustituye al DOF): `data/corpus/anexo-22.md`.

## Ver también

[Documentos de comercio exterior](documentos.md) · [IMMEX](../programas/immex.md) · [Valor en aduana](../contribuciones/valor-en-aduana.md) · [TIGIE y NICO](../clasificacion/tigie-nico.md) · [ANAM](anam.md)

> No es asesoría legal. Corrobora contra SIDOF, Diputados o SAT.
