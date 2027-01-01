# Estado del corpus

!!! warning "Métrica de gobernanza, no dictamen jurídico"
    Este dashboard mide revisión, frescura, extracción y trazabilidad del repositorio. **No mide corrección jurídica sustantiva** ni sustituye la revisión de la fuente oficial aplicable.

Última revisión registrada en metadata: **2026-08-15**.

## Resumen

| Métrica | Valor |
|---|---:|
| Páginas gobernadas | 80 |
| Wiki | 37 |
| Corpus de apoyo | 43 |
| Elegibles por estado para recuperación vigente | 6 (7.5%) |
| Con fuente referenciada | 74 (92.5%) |
| Con instrumento referenciado | 70 (87.5%) |
| Revisión jurídica `reviewed` | 19 (23.8%) |
| Requieren atención | 74 |
| Fuentes distintas referenciadas | 59 |
| Instrumentos distintos referenciados | 20 |

## Cobertura por sección

| Sección | Total | Elegibles | Reviewed | Atención |
|---|---:|---:|---:|---:|
| `aduana` | 12 | 2 | 7 | 10 |
| `clasificacion` | 3 | 0 | 0 | 3 |
| `contribuciones` | 4 | 1 | 1 | 3 |
| `corpus` | 43 | 0 | 2 | 43 |
| `exportacion` | 1 | 0 | 1 | 1 |
| `fundamentos` | 2 | 1 | 1 | 1 |
| `logistica` | 3 | 0 | 0 | 3 |
| `programas` | 7 | 2 | 3 | 5 |
| `rrna` | 4 | 0 | 4 | 4 |
| `wiki` | 1 | 0 | 0 | 1 |

## Estados

### `source_status`

| Estado | Páginas |
|---|---:|
| `current` | 36 |
| `partial` | 43 |
| `unknown` | 1 |

### `extraction_status`

| Estado | Páginas |
|---|---:|
| `not_applicable` | 37 |
| `partial` | 43 |

### `legal_review_status`

| Estado | Páginas |
|---|---:|
| `not_applicable` | 1 |
| `pending_review` | 60 |
| `reviewed` | 19 |

### `corpus_status`

| Estado | Páginas |
|---|---:|
| `not_applicable` | 38 |
| `partial` | 41 |
| `stale` | 1 |

## Cola de atención

Estas señales describen estado editorial/provenance. No equivalen por sí mismas a una conclusión jurídica incorrecta.

| Página | Sección | Señales |
|---|---|---|
| `data/corpus/anexo-01-formatos-modelos.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexo-02-tramites.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexo-03-aduanas-pita.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-04-horarios-aduanas.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-05-criterios-practicas-indebidas.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-06-consejo-clasificacion-arancelaria.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-07-ejidatarios-sin-padron.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-08-uso-exclusivo-importador-sin-padron.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-09-exentos-igi-equipo-medico.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-10-padron-sectorial.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-11-rutas-fiscales-transito.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-12-exportacion-temporal.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-13-multas-cantidades.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-14-hidrocarburos-petroliferos.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-15-distancias-plazos-transito.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-16-aduanas-transito-norte-sur.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-17-sin-transito-internacional.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-18-sin-deposito-fiscal.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexo-19-datos-inexactos-multa-184.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-20-marcas-nominativas.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-21-aduanas-exclusivas.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexo-22.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexo-23-mercancias-peligrosas-muestreo.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-24-control-inventarios-immex.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-25-puntos-revision-franja.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-26-noms-informacion-comercial.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-27-fracciones-sin-iva.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-28-mercancias-certificacion-iva-ieps.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexo-29-regimenes-prohibidos.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexo-30-scccyg.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/anexos-formatos-tramites.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/anexos-riesgo-logistica.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/casos-tipo-comex.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `missing_instrument_reference`, `missing_source_reference`, `pending_legal_review` |
| `data/corpus/criterios-anam-sat.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/fuentes-oficiales-comex-mx.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `missing_instrument_reference`, `missing_source_reference`, `pending_legal_review` |
| `data/corpus/ley-aduanera.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/noms-comercio-exterior.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review`, `source_not_current` |
| `data/corpus/noms-maestro-anexo-241.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `source_not_current` |
| `data/corpus/operacion-comex-base.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `missing_instrument_reference`, `missing_source_reference`, `pending_legal_review` |
| `data/corpus/reglamento-ley-aduanera.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `data/corpus/requisitos-pais-ejemplo.csv` | `corpus` | `missing_source_reference`, `source_not_current` |
| `data/corpus/rgce-2026.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `source_not_current` |
| `data/corpus/tigie-nico-notas.md` | `corpus` | `corpus_not_current`, `extraction_incomplete`, `pending_legal_review` |
| `docs/wiki/aduana/anam.md` | `aduana` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/aduana/cambios-2026.md` | `aduana` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/aduana/documentos.md` | `aduana` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/aduana/faq-anam.md` | `aduana` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/aduana/infracciones-pama.md` | `aduana` | `source_not_current` |
| `docs/wiki/aduana/manifestacion-valor.md` | `aduana` | `source_not_current` |
| `docs/wiki/aduana/pedimento-rgce.md` | `aduana` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/aduana/proceso-despacho.md` | `aduana` | `source_not_current` |
| `docs/wiki/aduana/recaudacion-anam.md` | `aduana` | `extraction_incomplete`, `missing_instrument_reference`, `source_not_current` |
| `docs/wiki/aduana/regimenes-aduaneros.md` | `aduana` | `source_not_current` |
| `docs/wiki/clasificacion/rrna.md` | `clasificacion` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/clasificacion/sistema-armonizado.md` | `clasificacion` | `missing_instrument_reference`, `pending_legal_review`, `source_not_current` |
| `docs/wiki/clasificacion/tigie-nico.md` | `clasificacion` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/contribuciones/aranceles.md` | `contribuciones` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/contribuciones/cuotas-compensatorias.md` | `contribuciones` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/contribuciones/valor-en-aduana.md` | `contribuciones` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/exportacion/index.md` | `exportacion` | `source_not_current` |
| `docs/wiki/fundamentos/padron-importadores.md` | `fundamentos` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/index.md` | `wiki` | `missing_instrument_reference`, `missing_source_reference`, `pending_legal_review`, `source_not_current` |
| `docs/wiki/logistica/incoterms.md` | `logistica` | `missing_instrument_reference`, `pending_legal_review`, `source_not_current` |
| `docs/wiki/logistica/logistica-internacional.md` | `logistica` | `missing_instrument_reference`, `missing_source_reference`, `pending_legal_review`, `source_not_current` |
| `docs/wiki/logistica/pagos-internacionales.md` | `logistica` | `missing_instrument_reference`, `pending_legal_review`, `source_not_current` |
| `docs/wiki/programas/drawback.md` | `programas` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/programas/immex.md` | `programas` | `source_not_current` |
| `docs/wiki/programas/prosec.md` | `programas` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/programas/reglas-de-origen.md` | `programas` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/programas/tlc-tmec.md` | `programas` | `pending_legal_review`, `source_not_current` |
| `docs/wiki/rrna/anexo-2-2-1.md` | `rrna` | `source_not_current` |
| `docs/wiki/rrna/anexo-2-4-1.md` | `rrna` | `source_not_current` |
| `docs/wiki/rrna/index.md` | `rrna` | `source_not_current` |
| `docs/wiki/rrna/reglas-criterios-se.md` | `rrna` | `source_not_current` |

## Cómo se calcula

Una página es elegible por estado para recuperación vigente cuando `source_status=current`, `legal_review_status=reviewed` y `corpus_status` es `current` o `not_applicable`. El JSON canónico está en `reports/corpus-coverage.json` y los límites de regresión están en `coverage-policy.yaml`.
