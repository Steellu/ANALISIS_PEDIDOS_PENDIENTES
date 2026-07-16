# src/utils/constants.py

COLUMN_MAPPING = {
    "Referencia del pedido/Fecha confirmación": "fecha_confirmacion",
    "Referencia del pedido/Fecha de Entrega": "fecha_entrega",
    "Referencia del pedido/Referencia del pedido": "ov",
    "Referencia del pedido/Referencia cliente": "referencia_cliente",
    "Cliente/NIF": "ruc",
    "Cliente/Entidad del nombre de la compañía": "cliente",
    "Producto/Categoría interna/Nombre completo": "categoria",
    "Producto/Producto/Material": "material",
    "Producto/Referencia interna": "codigo",
    "Producto/Nombre": "producto",
    "Cantidad": "cantidad",
    "Entregado": "entregado",
    "A facturar": "a_facturar",
    "Facturado": "facturado",
    "Producto/Peso Neto Real": "peso_unitario",
    "Precio unitario": "precio_unitario",
    "Moneda/Moneda": "moneda",
}

REQUIRED_COLUMNS = [
    "cantidad",
    "entregado",
    "peso_unitario",
    "cliente",
    "material",
    "producto",
    "ov",
    "fecha_entrega",
]

COL_PENDIENTE = "pendiente"

COL_PESO_PENDIENTE = "peso_pendiente"