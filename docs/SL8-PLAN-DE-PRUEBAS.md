# SL8 — Corpus y plan de pruebas

Propuesta de fixtures sintéticos deterministas. No son resultados ejecutados ni archivos PNG ya generados. Generar en tests mediante RGBA con colores distinguibles, píxeles de borde y hashes de referencia. Añadir muestra real aportada por el propietario fuera del repositorio salvo permiso/licencia.

| ID | Hoja / configuración | Oráculo |
|---|---|---|
| U01 | 128×96, 32×32 | 12 regiones |
| U02 | 240×96, 48×48 | 10 regiones, IDs legacy preservados |
| U03 | 256×128, 64×64 | 8 regiones |
| U04 | 192×256, 32×64 | 24 regiones |
| U05 | 288×96, 96×48 | 6 regiones |
| U06 | 70×70, margen 3 por lado, 32×32 | 4 regiones, primera (3,3,32,32) |
| U07 | 103×73, origen (3,3), paso 34×34, 32×32, sin margen final obligatorio | 6 regiones, última (71,37,32,32), huecos no seleccionables |
| U08 | 100×70, origen (4,6), celda 32×32 | 6 regiones, ninguna fuera de límites |
| U09 | 97×64, 48×32 | 4 regiones, aviso de resto de 1 px |
| U10 | 96×64, 32×32, dos celdas vacías | 6 regiones manuales; 2 diagnósticos de vacío |
| U11 | 96×64, última fila con huecos | No inventar sprites ocupados; orden reproducible |
| U12 | 128×96, rectángulos (2,3,20,30),(40,7,30,18),(75,50,45,40) | Selección manual exacta |
| U13 | U12, pivotes distintos | Canvas estable y alineación por pivote |
| U14 | 2048×2048, sprites grandes | Límites y cancelación |
| U15 | Cuerpo y arma separados | Ajuste/unión manual; detector no garantiza agrupación |
| U16 | Dos figuras en contacto | Corrección manual; no afirmar segmentación perfecta |
| U17 | Fondo opaco uniforme | Modo color configurable o manual; sin bloqueo |
| U18 | Atlas irregular con metadatos | Coordenadas y nombres exactos |
| U19 | Atlas rotado | Normalización explícita o rechazo claro |
| U20 | PNG de 37×59, sprite único | Región (0,0,37,59) |
| U21 | Clip U12, repetición y duraciones 100/125/150/200 | Secuencia e historial conservados, canvas común |
| U22 | Hoja SEALSWORN real autorizada | Comparar exportación v1 y flujo actual |

## Automatización
Probar geometría con oráculos anteriores, desbordamientos, límites, huecos, bordes semiabiertos y cancelación. Probar identidad tras edición/reordenación, migración de esquemas 1–7 (incluidos anchors/offsets de celdas no referenciadas), guardado/reapertura, repetición y duración. Comparar RGBA esperado y hashes de fuentes. Verificar GIF mediante decodificación independiente, canvas y tiempos con tolerancia de cuantización del formato. Validar JSON v1 exacto en campos y semántica, v2 contra contrato; probar TileLab con fixtures sin modificarlo. Casos inválidos: rectángulo fuera de imagen, UUID duplicado, fuente ausente, solape en operación de escritura, tamaños excesivos y cambios de layout con clips.

## Aceptación manual
Un bloque por flujo: importación manual/automática, edición libre, clips con tamaños distintos, exportación/reapertura/migración; comprobar ambos idiomas/temas y DPI. Incluir hoja problemática real del propietario. No repetir todas las pruebas a mano si están automatizadas. La CI histórica de 0.7.0 no constituye validación de SL8.
