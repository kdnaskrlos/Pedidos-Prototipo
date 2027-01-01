# Contrato de diseño vigente · v2.39.1

Esta es la única especificación activa. La base visual de los elementos protegidos es v2.36, no los experimentos posteriores. Los tokens numéricos y cromáticos están en design-system.css. Se conservan las variaciones deliberadas por pantalla y estado, no diferencias accidentales.

## Fundamentos
- Modo claro; escala de grises neutros. Acción negra y naranja de marca para crear pedido (no para todos los botones). Colores semánticos: vencido rojo, hoy punto amarillo, por avisar verde, por retirar morado, normal gris claro. Texto Hoy conserva el amarillo oscuro de contraste de v2.37. No confundir la señal de vencimiento con el estado de producción.
- Tipografía Plus Jakarta Sans; escala 12/16, 14/20, 16/22, 18/24, 24/32, 36/44. Pesos 400, 500, 600, 700; sin nuevos pesos arbitrarios. Espaciado en incrementos de 4 px, radio de control 12, tarjeta 16, flotante 24, píldora completa. Modal 2 px blur, fondo negro 35%; sombra compartida. Movimiento: 120/180/240/320 ms con curvas v2.36, respetar reducción de movimiento.
- Campos, foco, filtros de Pedidos y puntos del calendario: **protegidos con respecto a v2.36**. No cambiar color de contorno, estilos de error, focos, tamaño/forma de puntos, arrastre de filtros o estados activos sin aprobación. La agenda de registro es de solo lectura y mantiene la misma agenda.
- Iconos usan color neutro; excepción estados semánticos, WhatsApp, navegación activa, acciones sobre fondo oscuro y placeholders de referencias. Icono camiseta único sin check; más de clientes blanco sobre círculo negro. Sin barras de scroll visibles.

## Componentes y variantes
| Rol | Apariencia/patrón |
|---|---|
| Principal | negro, blanco, radio 12; una acción principal por contexto |
| Secundario | fondo gris sutil, texto negro, borde neutro |
| Outline | fondo blanco, borde neutro; cancelar, atrás, conservar |
| Ghost | transparente, sin borde; acción de baja jerarquía |
| Ghost destructivo | texto e icono rojo, sin borde; abre confirmación |
| Confirmación destructiva | rojo sólido, texto/icono blanco, ancho completo, primero; conservar/cancelar outline debajo |
| Creación | naranja para pedido, FAB circular negro exclusivamente para nuevo cliente |
| WhatsApp | verde sobre verde tenue, icono y texto coherentes |
| Modales | título 18/24 seminegrita, cabecera con cierre, divisor recto, cuerpo con espaciado de 16/20 y acciones con separación de 8; 44 px mínimo para botones de modal. Variantes justificadas: selector de fecha, ficha tipo panel, menú Más y avisos con navegación propia |
| Notificaciones | pastilla negra, sin X ni Rehacer, Deshacer cuando corresponde, gesto horizontal, no tapar acciones principales |
| Listas | filas con separadores rectos, no tarjetas nuevas; orden y cliente escaneables, miniatura compartida, inicial circular cliente |
| Selector segmentado | radio de campo común, animación suave ya aprobada; tipo en Datos y Pedidos; opciones sin desplazamiento por selección |

## Pantallas
- Inicio: prioridad solo producción; resumen sin vencidos blanco; seguimiento en texto neutro; avisos activos también visibles a admin. Menú Más sin título ni X, punto naranja por aviso del sistema; ajustes pendientes, modo prueba conservado.
- Pedidos: filtros originales, arrastrables, no duplicar filtros dentro/fuera; orden y posición conservados. Búsqueda «Buscar cliente o diseño». Ficha panel arrastrable, cabecera fija con grip en móvil, código y estado; editar usa registro; imágenes solo editables en edición. Totales negro, antes de lista. Precios: total y c/u (si >1) alineados con última línea de descripción. Separación 24 px entre lista, referencias/notas y totales; no mostrar huecos de referencias si no existen.
- Agenda: siete días semanales completos; puntos sin contorno añadido; no animación de lista automática. Swipe de meses; selector de fecha en ventana normal, selección de solo lectura, Confirmar selección sin abrir ficha.
- Registro: Datos/Prendas/Pago; sin cabecera de Nuevo pedido, sin X ni ghost Salir adicional. Atrás retorna etapa y Cancelar en Datos; Back del dispositivo conserva el borrador según flujo existente. Paso libre; errores únicamente al guardar. Personalizado muestra materiales y origen; país predeterminado +58, acepta cero nacional, valida diez dígitos tras normalizar; país no se muestra en selector cerrado. Notas autoexpanden, Enter genera viñeta solo durante edición, se eliminan filas vacías sin popup. Nombre y diseño capitalizados con conectores naturales.
- Prendas: tarjeta nueva expandida al ingresar; contraer/mostrar todo; contador fijo a la izquierda; opciones en ventanas comunes; color en 3 columnas; textos de opciones en una línea con elipsis. Precio unitario editable aquí; moneda común COP de inicio. Compacta vacía centrada; con datos precio abajo, chevron arriba.
- Pago: lista antes de referencias/notas y montos; prendas idénticas se agrupan respetando notas/precio. No aparece fila vacía ni ceros de placeholder de pago; total/subtotal/c-u coherentes. Referencias con + en primer hueco habilitado, restantes icono imagen gris tenue; notas automáticas editables con dato adicional naranja oscuro en flujo de texto. Sin separador entre notas y montos. Guardar sin modal final.
- Clientes: directorio y lista de selección enlazados; inicial circular, nombre y teléfono; directorio con FAB. Ficha de lectura con el teléfono en una segunda línea debajo del nombre, botón WhatsApp verde ancho completo; ghost eliminar y principal editar. Eliminación confirmada con el mismo patrón que aviso y pedido; texto breve con el nombre del cliente y la aclaración de que sus pedidos se conservan; no modificar pedidos históricos.
- Avisos y equipo: administrar aviso por item, eliminar dentro del editor; confirmar con rojo sólido primero. Activar/desactivar sin toast. Listados y separadores comunes; equipo muestra quién editó y cambios en hasta tres líneas con hora al final y sin código; Revisados cierra y notifica.

## Regla contra regresiones
No cambiar una familia por un caso aislado. Cuando un componente tenga una variante nueva, registrar propósito, parámetros y pantallas. Evitar reintroducir salidas eliminadas, focos nuevos, contornos de indicadores, barras de filtros alternativas, barras de scroll, paletas azules, referencias compactas sin aprobación, parpadeos de ventanas o avisos innecesarios.

## Contrato estructural v2.39
- Cabecera de escritorio: título y conexión comparten baseline; punto centrado respecto al texto de estado. En móvil fecha y conexión permanecen en la segunda fila, con truncamiento de fecha cuando sea imprescindible.
- Geometría de modales ordinarios: 20 px de margen horizontal, cuerpo 16 px vertical y gap 16 px; pie 12 px arriba / 16 px abajo / 8 px entre acciones. Los botones de cierre tienen área de 44 px. Confirmaciones destructivas conservan su estructura; agenda de registro y paneles especializados conservan su layout y scroll.
- Directorio y selector de clientes: inicial de 40 px, fila mínimo 64 px, separación 12 px y texto con interlínea de bloque de 4 px. El campo compuesto de cliente en Datos no es una fila de listado.
- Prendas: cantidad ocupa columna de 20 px y descripción comienza después de 12 px de separación en resumen móvil y ficha móvil; precio o c/u usa última baseline. Card compacta vacía centrada; con datos, chevron arriba y precio abajo. Precio editable alineado a la izquierda; lectura numérica a la derecha. La ficha de escritorio conserva sus columnas de precio unitario y total.
- Ritmo: 24 px de separación entre sectores de ficha y Pago, 16 px entre filas del resumen de prendas; notas con sangría compartida y sin alterar su proceso de edición. Los botones inferiores de registro comparten una geometría entre pasos.
- Los roles de documento se declaran con `data-cs-view`; las reglas comunes viven en design-system.css. No duplicar una regla de geometría en un estilo local; migrar su propiedad al componente compartido o documentar una variante necesaria.
