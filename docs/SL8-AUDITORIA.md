# SL8.0 — Auditoría estática de Universal SpriteSheets

Base auditada: main, cc1e23ca2eca0f4d9a93ce23a7d139e058c66ae9. Última release comprobada: v0.7.0. CI histórica de esta base: [46275758677](https://github.com/Farga-Studios/SpriteLab/actions/runs/46275758677), build, unit tests y smoke checks correctos. No se ha ejecutado una nueva compilación ni reproducido la incidencia en Windows durante esta auditoría. El estado del disco local es desconocido.

## Hallazgos confirmados por lectura del código

| ID | Evidencia | Impacto |
|---|---|---|
| A01 | Core/CellGrid.cs y GridLayout.cs: divisibilidad exacta, origen cero | Rechazo de hojas con restos, margen o separación |
| A02 | Core/GridSuggestion.cs: solo divisores del eje, proyección alfa, sesgo leve a tamaños comunes y proporciones cuadradas | Sugerencias poco útiles con fondos opacos o espaciados |
| A03 | App/Views/MainWindow.axaml.cs, OnApplyGrid: restaura campos ante excepción y bloquea cambios si existen clips, anchors u offsets | El usuario no puede corregir libremente una segmentación existente |
| A04 | Infrastructure/FrameDocument.cs: StoredFrame(Id,SheetId,Cell), UUID derivado de hoja e índice; ToViewer exige cuadrícula y misma hoja por clip | Persistencia y animaciones acopladas a celdas |
| A05 | Infrastructure/ViewerClip.cs y ViewerWorkspace.cs: secuencias int[], CellWidth/Height | Adaptador UI/persistencia dependiente de índices |
| A06 | Core/FrameOffset.cs, FrameAnchor.cs, AlignmentValidation.cs | Límites y umbrales basados en tamaño uniforme |
| A07 | Core/Export/FrameRaster.cs y Infrastructure/SpriteExport.cs | Raster y GIF de tamaño fijo, exportación JSON v1 referenciada por cell |
| A08 | Core/SheetValidation.cs, Processing/SpriteProcessor.cs | Diagnósticos, procesamiento y duplicados iteran celdas; adaptar igualdad a dimensiones heterogéneas |
| A09 | App/Views/SheetPreview.cs, CellStrip.cs, MainWindow.axaml.cs | Hit test, miniaturas, selección, onion skin y reproducción resuelven CellGrid |
| A10 | Infrastructure/ProjectStore.cs: esquemas 1–7, JSON estricto, offsets/anclajes requieren cuadrícula | No basta con agregar campos al manifiesto antiguo |
| A11 | tests/SpriteLab.Core.Tests/CellGridTests.cs y GridSuggestionTests.cs | Las pruebas exigen rechazo de 97×64/48×32 y sugerencias divisibles; son contratos históricos, no fallos de CI |

## Capacidades reutilizables
Core/Frame.cs ya representa UUID, rectángulo, ancla local y offset; AnimationTrack usa UUID, repeticiones y duraciones; SpriteAsset verifica límites y unicidad aunque exige CellSize. Geometry.cs usa rectángulos semiabiertos y comprobaciones con long. EditHistory, playback y timing requieren revisar sus adaptadores, no sustituirlos indiscriminadamente. Las etiquetas de dirección son libres; no se confirma una exigencia de ocho direcciones ni celdas cuadradas.

## Reproducciones deducidas, no ejecutadas
240×96 con 48×48: 10 celdas. 97×64 con 48×32: excepción. 192×256 con 32×64: 24 celdas válidas. Hoja 103×73 con margen 3, separación 2 y celdas 32×32: no representable mediante CellGrid actual. Fondo opaco: la proyección alfa no separa el fondo de los sprites.

## Pendientes antes de cambiar producción
Ejecutar baseline en entorno de desarrollo y obtener al menos una hoja real que reproduzca la incidencia. Revisar todos los consumidores de índices con búsqueda de referencias, incluidos batch export, historial y procesamiento, y confirmar el contrato de TileLab en su repositorio. La auditoría es estática; no acredita una prueba interactiva ni una refactorización terminada.
