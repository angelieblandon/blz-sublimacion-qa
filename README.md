# BLZ Sublimación — Proyecto final de QA

Proyecto final de la **Especialización en QA & Testing Engineering con IA** (DMC Institute).

**Autora:** Angelie Gissela Blandón Zárate
**Fecha:** diciembre de 2026

## Caso de negocio

BLZ Sublimación personaliza polos, gorras, tazas, platos, tomatodos, llaveros, bolsas de tela y láminas de metal. Hoy los pedidos se coordinan por WhatsApp e Instagram. El MVP es una tienda web donde el cliente cotiza, sube su diseño, confirma su pedido y registra su pago, y la administradora valida pagos, revisa diseños y lleva cada pedido hasta la entrega.

## Pipeline de QA aplicado

| Fase | Qué se hizo | Documento |
|---|---|---|
| Base | Caso de negocio | `docs/00_caso_de_negocio.md` |
| Base | Lista de requerimientos | `docs/01_lista_requerimientos.md` |
| Base | Historias de usuario base | `docs/02_historias_usuario_base.md` |
| Fase 1 | Auditoría de historias (Quality Gate 1) | `docs/03_auditoria_historias_fase1.md` |
| Fase 1 | Historias de usuario refinadas | `docs/04_historias_usuario_refinadas.md` |
| Fase 2 | Casos de prueba | `docs/05_casos_de_prueba_fase2.md` |
| Fase 3 | Estrategia basada en riesgos | `docs/06_estrategia_rbt_fase3.md` |
| Fase 4 | Escenarios exploratorios (SBTM) | `docs/07_escenarios_exploratorios_fase4.md` |
| Fase 5 | Ejecución de casos y evidencias | `qa/resultados_qa/` (pendiente) |

## Estructura

```text
blz-sublimacion-qa/
├── app/                 Sistema bajo prueba (MVP simulado de la tienda web)
├── docs/                Requerimientos, historias, auditoría, casos, riesgos y exploratorias
└── qa/
    ├── pruebas/         Pruebas automatizadas
    └── resultados_qa/   Reporte de ejecución, evidencias por caso y presentación
```

> El sistema en `app/` es una simulación construida para ejecutar los casos de prueba; no es una tienda en producción.
