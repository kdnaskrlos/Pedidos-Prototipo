# Comic Shop · Pedidos (prototipo)
Maqueta v2.20, independiente de la app operativa y sin Firebase. Datos de prueba.
Para GitHub Pages, publicar desde main / (root). No sustituir el repositorio de producción.
Cada actualización reemplaza index.html y cambia VERSION en sw.js. El navegador obtiene la nueva versión al volver a cargar la aplicación con conexión; no se recarga mientras se edita. Los cambios locales de pedidos de esta maqueta no son datos de producción.
Para probar localmente: python -m http.server 8000 (desde esta carpeta) y abrir http://localhost:8000.

Reglas v2.19: Por avisar usa verde de éxito y Por retirar/Recordar retiro usa morado #722ED1, tanto en puntos de agenda como en texto de estado. Total de prendas usa --cs-brand-text, alineado a la derecha. Selectores de prenda y etiqueta: una línea con elipsis; colores en tres columnas. Precio unitario se captura en Prendas y Pago lo resume, con moneda y abono editables.

Reglas v2.20: los campos de notas no permiten redimensionamiento manual; crecen y se reducen según el contenido. Modales de listas equivalentes: 8 px entre cabecera y listado (padding superior del cuerpo), 8 px entre filas adicionales al padding de cada componente. Seguimiento de Inicio mantiene texto neutro; los estados de pedido conservan sus colores. Totales de prendas a la izquierda con formato «Prendas totales: N».
