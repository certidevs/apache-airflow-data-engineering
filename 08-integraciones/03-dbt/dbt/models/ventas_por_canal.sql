select
    canal,
    count(*) as pedidos,
    sum(importe) as importe
from {{ source('brujula', 'ventas') }}
where estado = 'Entregado'
group by canal
