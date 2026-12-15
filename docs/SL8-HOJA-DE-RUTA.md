# SL8 — Hoja de ruta propuesta

Estado: auditoría estática sobre v0.7.0; implementación pendiente. No modificar main, actualizador ni otros repositorios.

| Fase | Entrega | Puerta de salida |
|---|---|---|
| SL8.0 | Auditoría, baseline y reproducción | Documentación, caso real y test baseline |
| SL8.1 | Modelo de regiones y adaptadores; esquema y migración | UUID y round-trip legado; sin regresiones |
| SL8.2 | Cuadrícula manual flexible | Márgenes, separación, restos, hit testing |
| SL8.3 | Regiones manuales y sprite único | Crear/editar rectángulos, undo/redo, protección de clips |
| SL8.4 | Animación, render, validación, procesamiento y exportación | Recorrido completo heterogéneo, v1 conservado, v2 documentado |
| SL8.5 | Detección automática mejorada | Candidatos con confianza, corrección manual, fondos opacos |
| SL8.6 | Importadores externos seleccionados | Aseprite y TexturePacker primero; otros según contratos |
| SL8.7 | Interoperabilidad TileLab | Validar parser y fixtures, sin modificar TileLab |
| SL8.8 | Compatibilidad y migraciones finales | Todos los esquemas históricos y guardado seguro |
| SL8.9 | Corpus y aceptación Windows | CI, pruebas funcionales y visuales, evidencia real |
| SL8.10 | Candidato 0.8.0 | Aprobación y publicación según proceso existente |

Agrupar SL8.1–4 como primera entrega funcional para Codex si el baseline lo permite. Ejecutar migración y pruebas de compatibilidad desde SL8.1, no esperar a SL8.8. SL8.5–7 segunda entrega. SL8.8–10 consolidación y aceptación. Estimación cuantitativa pendiente de inspección de consumidores y baseline; no prometer fechas. No publicar ni fusionar sin autorización. Mantener diseño, localización, exportaciones e infraestructura estable.

## Riesgos
- Alto: reasignación de IDs, pérdida de clips/anchors/offsets al cambiar segmentación.
- Alto: interpretar offsets baked dos veces o romper TileLab.
- Alto: canvas variable que produzca saltos, clipping o excesiva memoria.
- Medio: falsos positivos del detector, especialmente componentes separados y fondos opacos.
- Medio: rendimiento de hit testing y miniaturas con muchos rectángulos.
- Medio: solapes y procesamiento de regiones.
- Medio: proyectos antiguos incompatibles hacia atrás al guardar.
