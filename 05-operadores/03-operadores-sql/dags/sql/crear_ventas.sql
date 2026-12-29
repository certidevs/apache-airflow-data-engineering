CREATE TABLE IF NOT EXISTS ventas (
    pedido_id integer PRIMARY KEY,
    dia date NOT NULL,
    canal text NOT NULL,
    estado text NOT NULL,
    importe numeric(10, 2) NOT NULL
);
