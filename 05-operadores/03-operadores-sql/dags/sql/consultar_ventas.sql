SELECT pedido_id, canal, importe FROM ventas
WHERE canal = %(canal)s AND dia = %(dia)s
ORDER BY pedido_id;
