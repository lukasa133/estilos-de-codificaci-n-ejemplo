def calcular_descuento(precio, porcentaje_descuento):
    """
    Calcula el precio final luego de aplicar un descuento.

    Parámetros:
    precio (float): Precio original del producto
    porcentaje_descuento (float): Porcentaje de descuento a aplicar

    Retorna:
    float: Precio final con descuento
    """

    descuento = precio * (porcentaje_descuento / 100)
    precio_final = precio - descuento

    return precio_final


# PRUEBA
precio_producto = 100000
descuento = 15

precio_con_descuento = calcular_descuento(precio_producto, descuento)

print("Precio final:", precio_con_descuento)