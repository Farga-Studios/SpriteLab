# SL8 — Encargo de implementación, entrega A

## Contexto y límites
Repositorio Farga-Studios/SpriteLab, base estable v0.7.0. Leer SL8-AUDITORIA, SL8-ARQUITECTURA, SL8-HOJA-DE-RUTA, SL8-PLAN-DE-PRUEBAS, SL8-TILELAB-COMPATIBILIDAD y SL8-INTERFAZ-IMPORTACION. Revisar cambios locales y remoto antes de comenzar; preservar trabajo del usuario. Trabajar en rama independiente basada en main vigente e incorporar documentos de planificación sin fusionar main. No tocar TileLab, SEALSWORN, Updater ni otras aplicaciones. No publicar ni fusionar.

## Fase inicial
Ejecutar baseline dotnet test SpriteLab.slnx -c Release y build/smoke conforme al workflow. Generar corpus con python TestAssets/SL8/generate_corpus.py <directorio temporal>; verificar manifiesto y caso real del propietario si disponible. Buscar todos los consumidores de CellGrid, índices, offsets y anchors. Registrar estado exacto y riesgos. Si falla baseline, diagnosticar sin ocultar fallos.

## Implementación SL8.1–4
1. Modelo de regiones explícitas por fuente, UUID estable, rectángulo, ancla opcional, offset, nombre, índice legacy cuando corresponda. Ocurrencias de animación referencian UUID con duración independiente. Adaptar modelos existentes; no reescribir todo ni relajar CellGrid legado indiscriminadamente.
2. Generador de cuadrícula flexible con origen, márgenes finales, separación, filas/columnas opcionales, restos y límites. Previsualizar, validar y probar huecos. Mantener comportamiento histórico en el adaptador legado.
3. Selección manual libre y sprite individual, edición de rectángulos e historial. Proteger regiones referenciadas; nunca reasignar por índice ni perder clips/pivotes/offsets silenciosamente.
4. Adaptar timeline, preview, onion skin, validación, procesamiento, raster, exportación PNG/JSON/GIF y batch a regiones. Canvas común con pivotes para tamaños variables; preservar semántica de recorte legacy. Documentar solapes y evitar escrituras ambiguas. Clips de varias hojas pueden diferirse si se documenta; no comprometer exportación legacy con pérdida.
5. Migración no destructiva de esquemas 1–7 al nuevo esquema propuesto, preservar UUID legacy y metadatos de celdas no referenciadas. No sobrescribir original durante migración. Probar round-trip.
6. Exportación v1 fiel para flujo existente y compatibilidad v1 con regiones heterogéneas de una hoja según documento TileLab; IDs persistentes, offsets baked, ancla corregida. Si no puede representarse fielmente, rechazar claramente. Diseñar v2 sin declarar soporte directo de TileLab. Verificar parser y prueba de importación real cuando sea posible.

## Validación
Ejecutar regresiones completas, pruebas del corpus por fase, hashes de fuente, píxeles y timing, migración, errores y cancelación. Pruebas automáticas de UI cuando sean viables y checklist Windows reducido. El validador del corpus verifica fixtures, no la aplicación; añadir tests de comportamiento en .NET. U22 real pendiente si no hay recurso autorizado. No afirmar validación si no se ejecutó.

## Entrega
Una compilación de aceptación Windows y una PR borrador para SL8.1–4, con commits identificables, CI verde y reporte de cambios, arquitectura, limitaciones, número real de tests, rutas y pruebas manuales. Detenerse ante incompatibilidades no resueltas o cambios de alcance y documentarlos. SL8.5–7 (detección e importadores) no autorizados por este documento; requerir aprobación posterior. No fusionar, etiquetar ni publicar. Versión objetivo provisional 0.8.0. El presente documento es una especificación de trabajo; su ejecución depende de autorización y disponibilidad del entorno.
