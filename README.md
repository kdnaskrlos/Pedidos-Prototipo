# Comic Shop · Pedidos (prototipo)
Versión **2.38.1**. Maqueta independiente de producción, sin Firebase y con datos de prueba. No sustituye ni modifica la app operativa.

La instalación PWA se actualiza al volver a abrir o recargar con conexión. Publicación: GitHub Pages, rama main / raíz. Para probar: `python -m http.server 8000`.

## Fuente única del diseño
- `design-system.css`: tokens semánticos de color, tipografía, espaciado, radios, alturas, sombras, movimiento y variantes compartidas. Se integra en los cinco documentos autónomos. No crear otra paleta ni sobrescribir un token por pantalla.
- `DESIGN.md`: contrato vigente. Las reglas antiguas están en el historial de Git; no se usan como especificación activa.
- `AUDITORIA_UI.md`: matriz de comparación, decisiones y verificaciones de esta fase.
- `scripts/approved-ui-v236.json`: contrato protegido de los elementos aprobados en v2.36, obtenido del commit anterior a la consolidación.

## Flujo de cambios
1. Revisar DESIGN.md. Si el cambio afecta un componente común, aplicarlo a todas las instancias; las excepciones han de estar documentadas.
2. Modificar tokens/variantes en design-system.css. Después: `python scripts/sync-design.py`.
3. `python scripts/consolidate-css.py` elimina reglas históricas demostrablemente redundantes, sin reordenar el cascade ni borrar fallbacks.
4. Ejecutar `python scripts/test-ui.py` (Python 3 y Node.js). No actualizar el contrato v2.36 para saltarse una regresión; cambiarlo solo tras una aprobación explícita.
5. Revisar funcionamiento y capturas móviles/escritorio; actualizar versión de index.html y sw.js. No añadir un bloque por cada versión, ni copiar estilos globales al final para emparchar un único caso.
