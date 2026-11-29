# SpriteLab 0.7.0 — candidata Windows x64

Extrae todos los archivos del ZIP en una carpeta nueva y ejecuta SpriteLab.App.exe. No necesita el SDK de .NET ni Python. No copies sólo el ejecutable: necesita sus archivos adjuntos. Mantén los proyectos de sprites fuera de la carpeta de la aplicación.

El artefacto de GitHub Actions es privado y temporal (14 días). El SHA-256 corresponde al ZIP interior. No es una release pública ni un instalador firmado. La prueba automática de arranque no abre la ventana; verifica manualmente la interfaz, importación, selección de celdas, cambio de recursos, guardado y reapertura.

Quitar un recurso no elimina su archivo original ni las copias de fuentes existentes. La recuperación desde backup todavía no está disponible. La reproducción permite FPS y duración individual. Los proyectos guardados en esquema 5 requieren SpriteLab 0.1.3 o posterior.

The CI artifact also includes a per-user Inno Setup installer and its SHA-256. Installer is not Authenticode-signed yet. User guides ES/EN included. Source code stays private.

Los candidatos locales 0.7.0 incluyen SHA256SUMS y su firma RSA separada. El instalador se autentica mediante los metadatos del actualizador 0.3.0.
