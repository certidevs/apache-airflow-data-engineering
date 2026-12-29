INSERT INTO ventas (pedido_id, dia, canal, estado, importe)
VALUES (%(pedido_id)s, %(dia)s, %(canal)s, %(estado)s, %(importe)s)
ON CONFLICT (pedido_id) DO NOTHING;
