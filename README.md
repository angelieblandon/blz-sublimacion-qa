# BLZ Sublimación — Proyecto final de QA

Proyecto final de la **Especialización en QA & Testing Engineering con IA** (DMC Institute).

**Autora:** Angelie Gissela Blandón Zárate
**Fecha:** diciembre de 2026

## Caso de negocio

BLZ Sublimación personaliza polos, gorras, tazas, platos, tomatodos, llaveros, bolsas de tela y láminas de metal. Hoy los pedidos se coordinan por WhatsApp e Instagram. El MVP es una tienda web donde el cliente cotiza, sube su diseño, confirma su pedido y registra su pago, y la administradora valida pagos, revisa diseños y lleva cada pedido hasta la entrega.

## Resultado

| Indicador | Valor |
|---|---|
| Casos de prueba | 203 |
| Ciclo 1 | 195 aprobados, 5 fallidos, 3 bloqueados |
| Ciclo 2 (regresión completa) | **200 aprobados, 0 fallidos, 3 bloqueados** |
| Defectos | 1 encontrado (DEF-01), corregido y verificado; 0 abiertos |
| Decisión | **Go condicionado** a verificar HTTPS, navegadores y respaldo al publicar |

## Entregables

| # | Entregable | Archivo |
|---|---|---|
| 1 | Presentación | `qa/resultados_qa/presentacion_ejecutiva_qa.pptx` |
| 2 | Lista de requerimientos | `docs/01_lista_requerimientos.md` |
| 3 | Historias de usuario base | `docs/02_historias_usuario_base.md` |
| 4 | Historias de usuario refinadas | `docs/04_historias_usuario_refinadas.md` |
| 5 | Reporte de ejecución de casos | `qa/resultados_qa/reporte_ejecucion_casos.md` |

## Pipeline de QA aplicado

| Fase | Qué se hizo | Documento |
|---|---|---|
| Base | Caso de negocio | `docs/00_caso_de_negocio.md` |
| Base | Requerimientos e historias base | `docs/01_…` y `docs/02_…` |
| Fase 1 | Auditoría de historias con la skill `auditar-hu` (Quality Gate 1) | `docs/03_auditoria_historias_fase1.md` |
| Fase 1 | Historias refinadas, aprobadas en el Quality Gate 1 | `docs/04_historias_usuario_refinadas.md` |
| Fase 2 | Casos de prueba | `docs/05_casos_de_prueba_fase2.md` |
| Fase 3 | Estrategia basada en riesgos | `docs/06_estrategia_rbt_fase3.md` |
| Fase 4 | Escenarios exploratorios (SBTM) | `docs/07_escenarios_exploratorios_fase4.md` |
| Fase 5 | Ejecución, evidencias, reporte y presentación (tras el Quality Gate 2) | `qa/resultados_qa/` |

## Estructura

```text
blz-sublimacion-qa/
├── app/                      Sistema bajo prueba: MVP simulado de la tienda web
│   ├── servidor.py           API REST (FastAPI + SQLite)
│   └── static/               Pantallas web
├── docs/                     Caso de negocio, requerimientos, historias, auditoría, casos, riesgos y exploratorias
└── qa/
    ├── pruebas/              203 casos automatizados (requests + Playwright) y su ejecutor
    └── resultados_qa/
        ├── reporte_ejecucion_casos.md
        ├── presentacion_ejecutiva_qa.pptx
        ├── resultados_ciclo1.json, resultados_ciclo2.json
        ├── evidencias/TC-XXX/      Evidencia de cada caso (peticiones, respuestas, verificaciones, capturas)
        └── ciclo1_fallidos/        Evidencia de los fallos del ciclo 1
```

## Cómo ejecutar

Requiere Python 3.10 o superior. En Windows, los comandos se escriben en PowerShell desde la carpeta del repositorio.

```powershell
pip install -r app/requirements.txt requests playwright pillow
python -m playwright install chromium

# Ver la tienda en modo de prueba, con datos de ejemplo
cd app
$env:BLZ_MODO_PRUEBA = "1"
python -m uvicorn servidor:app --port 8765
# Abrir http://localhost:8765
# Clienta: rosa.diaz@correo.test / Blz2026clave
# Administradora: admin@blzsublimacion.test / Blz2026Admin

# Ejecutar los 203 casos (el ejecutor levanta su propio servidor)
cd qa/pruebas
python ejecutar.py --ciclo 2
python generar_reporte.py
```

En Linux o macOS, la variable se define así: `BLZ_MODO_PRUEBA=1 python -m uvicorn servidor:app --port 8765`.

> El sistema en `app/` es una simulación construida para ejecutar los casos de prueba; no es una tienda en producción. Las cuentas y datos son ficticios.
