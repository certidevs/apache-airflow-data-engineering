INSERT INTO ventas (pedido_id, dia, canal, estado, importe)
VALUES
    (%(p0)s, %(d0)s, %(c0)s, %(e0)s, %(v0)s),
    (%(p1)s, %(d1)s, %(c1)s, %(e1)s, %(v1)s),
    (%(p2)s, %(d2)s, %(c2)s, %(e2)s, %(v2)s),
    (%(p3)s, %(d3)s, %(c3)s, %(e3)s, %(v3)s),
    (%(p4)s, %(d4)s, %(c4)s, %(e4)s, %(v4)s),
    (%(p5)s, %(d5)s, %(c5)s, %(e5)s, %(v5)s),
    (%(p6)s, %(d6)s, %(c6)s, %(e6)s, %(v6)s),
    (%(p7)s, %(d7)s, %(c7)s, %(e7)s, %(v7)s),
    (%(p8)s, %(d8)s, %(c8)s, %(e8)s, %(v8)s)
ON CONFLICT (pedido_id) DO NOTHING;
