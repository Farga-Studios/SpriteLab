# SL8 — Diseño funcional de importación (propuesta)

## Objetivo
Cualquier PNG debe poder convertirse en al menos una región utilizable sin que el usuario necesite detectar una cuadrícula. Mantener el flujo rápido actual y el Design System, ES/EN, claro/oscuro y navegación por teclado.

## Pantalla
Cabecera: nombre de la imagen, dimensiones, selector de modalidad, ayuda. Centro: lienzo con zoom, pan, ajuste a pantalla, transparencia y overlay. Inspector lateral: parámetros de modalidad y lista de regiones. Pie: contador de regiones, advertencias, Cancelar y Aplicar. No modificar el proyecto ni los PNG hasta aplicar; Cancelar devuelve estado anterior.

### Modalidades
- Cuadrícula automática: candidatos ordenados, confianza cualitativa y previsualización, editar candidato manualmente. Baja confianza no bloquea la importación.
- Cuadrícula manual: ancho/alto, origen X/Y, margen final derecho/inferior, separación X/Y, filas/columnas opcionales, resto visible. No duplicar margen inicial y origen. Campos numéricos y ajuste en lienzo; validación inmediata.
- Regiones manuales: arrastrar para crear, seleccionar, mover, redimensionar, eliminar, duplicar, renombrar; coordenadas exactas, ajuste magnético opcional, undo/redo. Vista de solapes y orden de selección determinista.
- Imagen completa: una región; disponible siempre para PNG válido.
- Detección de regiones (entrega B): transparencia/fondo uniforme configurable, tolerancia, tamaño mínimo y unión/separación manual.
- Atlas (entrega B): seleccionar JSON y fuentes, identificar formato, vista de rectángulos, advertir formatos no soportados; nunca afirmar compatibilidad universal sin verificar.

## Flujos
Importación rápida: si el usuario conoce la celda, puede escribir ancho y alto y aplicar con origen y separación cero por defecto. Hoja irregular: abrir PNG, seleccionar regiones manuales, dibujar tres, aplicar, crear clip, reproducir y exportar. Hoja opaca: escoger modo manual o segmentación por color si disponible. Cambiar modo sobre una hoja existente: previsualizar diferencias, preservar UUID de regiones coincidentes y bloquear eliminación de referencias sin decisión explícita. No borrar clips, anchors ni offsets automáticamente.

## Comportamiento
Selección en hueco devuelve ninguna región; clic en solape permite elegir región mediante lista. Rectángulos semiabiertos; zoom no altera coordenadas. Estado de selección consistente entre lienzo, inspector y línea de tiempo. Mostrar motivo y acción correctiva de errores; evitar mensajes que exijan dividir exactamente toda la imagen. No agregar edición pictórica ni generación artística.

## Aceptación
Recorridos U06/U07/U09, U12/U21 y U20; verificar interacción en Windows, temas, idioma, escalado y teclado. La interfaz descrita es especificación, no implementación ni mockup aprobado.
