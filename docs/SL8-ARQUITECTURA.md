# SL8 — Arquitectura propuesta (pendiente de validación técnica)

## Decisión
Evolucionar el modelo existente de Frame/AnimationTrack hacia regiones explícitas. No reescribir todo ni relajar CellGrid globalmente: los consumidores actuales presuponen una cuadrícula completa. Mantener el adaptador legado mientras se migra cada consumidor.

### Modelo lógico
Fuente inmutable (UUID, PNG, dimensiones) -> catálogo de regiones (UUID persistente, UUID fuente, rectángulo semiabierto, nombre opcional, procedencia) -> ocurrencias ordenadas (referencia a región, duración y futuras excepciones) -> clips/tracks. Reutilizar Frame cuando su contrato sea adecuado; no duplicar dos identidades para la misma unidad sin necesidad. Pivote local y offset por región, conservar ausencia de ancla explícita, no convertir null a cero. Las ocurrencias repetidas conservan identidad de región y timing independiente. Multihoja es objetivo posterior.

### Cuadrícula como generador
GridSpec propuesto: cellWidth/Height, originX/Y, marginRight/Bottom, spacingX/Y, filas/columnas opcionales. Origen equivale al margen izquierdo/superior, no sumar ambos. Paso = tamaño + separación; región (originX+c*stepX, originY+r*stepY,w,h). Capacidad por eje = floor((disponible+spacing)/(cell+spacing)), si disponible >= cell; usar long y límites de recuento. Restos fuera de las celdas se ignoran con aviso; no recortar celdas parciales automáticamente. Hit test en hueco devuelve null. Previsualizar antes de aplicar. Opción de imagen completa y rectángulos manuales aun sin detector. Cambios de segmentación no deben destruir clips: conservar UUID si coincide región, presentar diferencias y permitir conservar regiones referenciadas o cancelar. Nunca reasignar por índice silenciosamente.

### UI propuesta
Importar PNG -> elegir cuadrícula automática/manual, regiones manuales, detección de regiones (posterior) o imagen completa. Parámetros en inspector con previsualización, aplicar/cancelar. Lista de regiones con miniatura/nombre, selección e historial. Mantener flujo rápido para hojas SEALSWORN, ES/EN, temas y Design System. Si baja confianza, ofrecer alternativas, no forzar cuadrícula.

### Persistencia y compatibilidad
Esquema 8 provisional para rectángulos explícitos; validar versiones 1–7 y migrar en memoria sin sobrescribir fuente. Para celda legacy conservar FrameDocument.FrameId(sheetId,cell) y mapear offsets/anclajes incluso si la celda no está en clips. Conservar todas las celdas utilizables, secuencia, UUID y timing. Pruebas de round-trip y migración sin pérdida. Guardar nuevo esquema solo mediante acción explícita o Guardar como con advertencia de incompatibilidad hacia atrás. Mantener hashes, fuentes y guardado transaccional. No introducir contenedor ZIP en esta etapa sin decisión independiente.

### Renderizado, validación y exportación
Resolver región y fuente en lugar de CellGrid; canvas de animación estable calculado a partir de extents relativos al pivote y offset, con límites y preview. Preservar el raster legado y su recorte para exportaciones v1. Para regiones heterogéneas proponer JSON v2 con UUID, fuente, rectángulo, dimensiones originales y offsets baked; no cambiar el significado de campos existentes. Mantener v1 cuando el proyecto es representable fielmente. En GIF usar canvas común y duraciones existentes. Diagnósticos de borde y alineación según región; duplicados requieren mismas dimensiones antes de comparar píxeles. En operaciones de procesamiento con regiones solapadas, impedir escrituras ambiguas o generar derivados independientes; nunca modificar fuente.

### TileLab
No modificar su repositorio. Confirmar su parser y probar fixtures v1 actuales; definir v2 como contrato propuesto, no afirmar compatibilidad hasta probarlo. Rotación y trimming externos requieren normalización explícita; no interpretar orientación o pivotes sin verificar la convención del formato.

## Alternativas descartadas provisionalmente
Solo cambiar el detector: no resuelve persistencia/exportación. Relajar divisibilidad sin adaptar hit testing: índices inválidos y riesgos de recorte. Reescritura completa: desperdicia modelos y pruebas existentes. Introducir todos los formatos externos a la vez: aumenta riesgos y retrasa la solución manual.
