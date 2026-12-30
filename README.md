# Comic Shop · Pedidos (prototipo)
Maqueta v2.22, independiente de la app operativa y sin Firebase. Datos de prueba.
Para GitHub Pages, publicar desde main / (root). No sustituir el repositorio de producción.
Cada actualización reemplaza index.html y cambia VERSION en sw.js. El navegador obtiene la nueva versión al volver a cargar la aplicación con conexión; no se recarga mientras se edita. Los cambios locales de pedidos de esta maqueta no son datos de producción.
Para probar localmente: python -m http.server 8000 (desde esta carpeta) y abrir http://localhost:8000.

Reglas v2.19: Por avisar usa verde de éxito y Por retirar/Recordar retiro usa morado #722ED1, tanto en puntos de agenda como en texto de estado. Total de prendas usa --cs-brand-text, alineado a la derecha. Selectores de prenda y etiqueta: una línea con elipsis; colores en tres columnas. Precio unitario se captura en Prendas y Pago lo resume, con moneda y abono editables.

Reglas v2.20: los campos de notas no permiten redimensionamiento manual; crecen y se reducen según el contenido. Modales de listas equivalentes: 8 px entre cabecera y listado (padding superior del cuerpo), 8 px entre filas adicionales al padding de cada componente. Seguimiento de Inicio mantiene texto neutro; los estados de pedido conservan sus colores. Totales de prendas a la izquierda con formato «Prendas totales: N».

Reglas v2.21: vencido usa un solo rojo #C62828 (texto e indicador, fondo claro); hoy indicador #EAB308 y texto #806100 por contraste, fondo #FEF9C3; normal indicador gris claro #B8BEC6. Toast común: fondo #E8EEF5, texto #26384C, acción #264D7A, radio 12 px; descarte horizontal animado, sin X. Cabecera de ficha fija, blanca, código y estado 12/16, grip móvil. Moneda por pedido, selector sincronizado; no hay conversiones implícitas. Capitalización de nombres y títulos con conectores españoles. Las notas mantienen estructura y saltos de línea; Enter no avanza en notas.

Reglas v2.22: iconos neutros en --cs-icon-neutral (#475569); excepción placeholders de referencias --cs-icon-placeholder (#CBD5E1). Mantener colores semánticos de estado, navegación activa y contraste sobre fondos oscuros. Ficha: imágenes solo se cargan en edición, huecos de solo lectura; cierre móvil mediante grip y escritorio mediante X. Cambios del equipo: metadata y fecha/hora en flujo natural, separadores rectos. Pago: referencias vacías en acción compacta; notas, contador verde y lista de prendas antes de moneda/abono. Calendario: cerrar teclado antes de abrir y evitar navegación duplicada al cerrar.
