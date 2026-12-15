# SL8 — Compatibilidad con TileLab

## Evidencia
Revisión estática de TileLab main, árbol 77d846d5504f26b2b32751a3ebdb17eda59e8f78: [SpriteImport.cs](https://github.com/Farga-Studios/TileLab/blob/main/src/TileLab.Infrastructure/SpriteImport.cs). Esta revisión no equivale a ejecución de una importación; verificar también la rama vigente de TL1.1/TL2 si procede.

- sprites.json schema_version=1: se leen sheet_id, file, cell, x/y/width/height, anchor_x/y y tracks con duration_ms. ID de catálogo = sheet UUID sin guiones + "/" + cell. El importador admite rectángulos heterogéneos en esta ruta; no exige cuadrícula.
- project.spritelab.json: únicamente versiones 1 y 7. Reconstruye cuadrícula estrictamente divisible desde cell_width/height, comprueba SHA-256 y dimensiones de PNG. Para v7 convierte UUID de FrameDocument a IDs de celda y lee duraciones, offsets y anclas. No soporta un futuro esquema 8 directamente.
- Exportación v1: offsets ya aplicados al PNG y ancla corregida. TileLab no reaplica esos offsets en la ruta sprites.json; conservar esta semántica. En importación de proyecto los offsets sí se conservan como metadato.
- No se ha modificado TileLab.

## Decisión propuesta
Mantener exportación legacy v1 exacta cuando proceda y ofrecer modo de compatibilidad para regiones arbitrarias de una misma hoja: PNG individuales, cell entero único persistente por hoja, rectángulos reales, ancla local tras corrección, duración efectiva, sin offsets reaplicables. No reutilizar un número tras borrar región. Esto aprovecha el parser existente; demostrarlo con pruebas antes de declararlo compatible. Para clips multihoja, rotación no normalizada o semántica no representable: rechazar exportación legacy con diagnóstico, o definir conversión explícita sin pérdida; no truncar animaciones.

Mantener formato nativo v8 propuesto y exportación v2 separada con UUID. La importación directa v8 en TileLab queda fuera de esta entrega; coordinarla en una fase posterior, con autorización. No forzar downgrade ni cambiar el significado de cell en proyectos antiguos.

## Puertas de aceptación
1. Exportar fixture U02 con secuencia repetida y duraciones; comparar IDs y semántica con 0.7.0.
2. Exportar U12/U21 en modo compatible v1; importar realmente en TileLab, validar regiones heterogéneas, pivotes, timing, repeticiones, PNG y ausencia de doble offset.
3. Probar reordenación y eliminación de regiones manteniendo IDs de exportación.
4. Verificar importación de proyecto histórico v7. Probar rechazo explícito de v8 directo sin modificación de datos.
5. Contrastar parser de la rama más reciente de TileLab antes de aceptación.
