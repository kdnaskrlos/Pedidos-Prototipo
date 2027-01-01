# Auditoría de consolidación · v2.38.1

Alcance: cinco documentos reales del prototipo (shell, registro, agenda de registro, ficha móvil y ficha escritorio), sus CSS, marcado y lógica. Referencia v2.36 del repositorio: blob 8417cb02efed8de5f2794f7223fd0249e22cafee. No se ha modificado producción. Las diferencias de contexto legítimas no requieren que todos los componentes tengan la misma geometría.

| Familia | Comparación entre pantallas / hallazgo | Acción |
|---|---|---|
| Colores y estados | Paleta y estados repetidos en los cinco documentos | Fuente única; punto, foco, borde originales; rojo único para acciones destructivas |
| Tipografía, pesos, escala | Registro tenía su propia escala, otras vistas valores repetidos | Escala original centralizada; título y acción de modal usan los mismos tokens |
| Radios, espaciado, alturas | Apariencia de variantes y tamaños de modales dispersos | Tokens comunes, sin alterar controles protegidos; confirmación y acciones estándar coherentes |
| Sombras, blur, movimiento | Nombres distintos para los mismos tiempos y curvas | Alias de una sola escala; respetar motion reducido y ventanas especiales |
| Botones | Misma intención con estilos distintos en shell, registro y ficha | Variantes principal, outline, secundaria, ghost, peligro y confirmación centralizadas; preservar excepciones crear/WhatsApp |
| Eliminar cliente/aviso/pedido | Cliente usaba ghost como confirmación; aviso sólido; ficha orden inverso | Confirmación rojo sólido primero, cancelar outline, misma cabecera, cuerpo, divisor y separación |
| Otros modales | Ficha tenía familia utility aislada, sin cabecera común | Cabecera, cierre, tipografía, padding y acciones comunes; selectores y paneles especiales conservados |
| Registro | Salir duplicado en pasos 2/3, confirmar cambio de tipo en rojo pese a conservar prendas | Quitar Salir adicional, cambio de tipo principal negro, conservar borrador y Cancelar en Datos |
| Foco, campos, búsqueda, errores | v2.37 alteró foco y contrastes de borde | Restaurados por comparación de declaraciones efectivas de v2.36; no se impone un nuevo foco global |
| Filtros y segmentos | v2.37 añadió flechas y distribución distinta | Restaurar funciones, labels, CSS y orden personalizado; excluir de variantes genéricas |
| Calendario y puntos | Contorno y tamaños de v2.37 no aprobados | Restaurar CSS original exacto en ambas agendas; mantener solo corrección de domingo |
| Fichas de pedido | Ficha móvil/escritorio tienen jerarquía y montos correspondientes al medio | Conservar grip, layout y alineación aprobados; unificar acciones/ventanas |
| Listados y miniaturas | Pedidos/Inicio/Agenda/Equipo comparten componentes; clientes tiene inicial propia | Preservar patrones de fila, separación e iconos; no unificar miniaturas de naturaleza distinta |
| Referencias y notas | Ficha lectura frente a registro edición; variantes deliberadas | Conservar y documentar; no resucitar galerías vacías ni cambiar notas |
| Pagos | Totales, agrupación y precio unitario | Preservar lógica corregida; comprobar casos con unidades, nota distinta y datos incompletos |
| Toasts | Historial gris/negro, Rehacer eliminado | Token negro vigente; mantener solo Deshacer y descarte |
| Responsive | Diferencias móviles/escritorio y agenda embebida | No imponer reglas globales sobre filtros/campo; mantener tamaños/estados aprobados |
| Estilos históricos | Bloques de más de 30 versiones sucesivas y declaraciones duplicadas | Consolidación conservadora; 1.043 declaraciones repetidas/sobrescritas retiradas en primera pasada, 129 de variantes retiradas adicionalmente; 365 reglas vacías/redundantes y 199 bloques históricos coalescidos en primera pasada. Se mantienen fallbacks y diferencias de contexto |
| Prevención | README contenía reglas contradictorias de versiones viejas | Contrato vigente único, fuente de tokens y prueba de regresión v2.36 |

Verificación automática: sintaxis JS de los cinco documentos; sincronización de tokens e idempotencia de limpieza; 1.379 declaraciones efectivas de familias protegidas idénticas a v2.36; funciones originales de filtros; orden de confirmación y variantes; cantidades, totales, agrupación, teléfono, errores incompletos y semana lunes-domingo. La eliminación de todas las reglas históricas no demostrablemente redundantes no es segura: se conservaron las que podrían afectar cascada, comportamientos específicos o navegadores. Las pruebas estáticas no equivalen a una auditoría visual de cada combinación de resoluciones, teclado virtual, gestos táctiles y estados; se debe completar esa comprobación en dispositivos reales antes de declarar la consolidación final.

Revisión visual v2.38: navegador de escritorio, cliente/ver/eliminar/cancelar, filtros originales, ficha de pedido/eliminar/conservar, pasos Datos/Prendas/Pago, calendario de registro en lectura. No se eliminaron registros. La ficha mostraba un doble divisor en la cabecera de confirmación y el oscurecimiento se cortaba al borde del iframe; v2.38.1 retira el divisor duplicado y extiende el fondo de la ventana; las confirmaciones llevan icono de papelera consistente. Se conservan las limitaciones de pruebas táctiles, teclado móvil y todas las combinaciones de resoluciones.

## v2.39.0 — Consolidación de alineaciones (base v2.38.1)
- Contrato de geometría común en cinco documentos: cabecera, filas de clientes, seguimiento y equipo, modal ordinario, acciones, listas de prendas, compactas, totales, referencias, etapas y notas.
- 70 declaraciones locales de geometría retiradas por una migración de propiedad/selector explícita; no se borraron reglas no demostrablemente obsoletas. Limpieza histórica automática idempotente, sin otras declaraciones candidatas.
- El script de migración declara el rol de cada documento, sin introducir reglas de color, foco o lógica de interacción. Alineación del precio editable es una excepción de geometría explícita.
- Pruebas estáticas: 1.379 declaraciones protegidas y funciones de filtros intactas; sintaxis de JS de las cinco vistas; lógica JS idéntica a base salvo versión y HTML incrustado; pruebas de totales, notas/agrupación, teléfono, semana y sincronización de CSS.
- Se conserva el sistema de colores, iconos, radios, campos, foco, animaciones, indicadores de agenda y no se cambia lógica comercial. La revisión visual de todos los estados y anchos móviles no está certificada: el Chromium local no dispone de ejecutable. Se requiere prueba en dispositivo antes de tratarlo como cierre final de UX.
