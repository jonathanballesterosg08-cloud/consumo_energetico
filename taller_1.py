categoria = ""
precio_kwh = 0
recomendacion = ""
print("*** bienvenido ***")

consumo = int(input("ingrese consumo: "))
if consumo > 0 and consumo <=100:
    categoria = "Bajo"
    precio_kwh = consumo * 450
    recomendacion = "Excelente ahorro energético"
elif consumo>= 101 and consumo <= 200:
    categoria = "Medio"
    precio_kwh =consumo * 500
    recomendacion = "Consumo normal"
elif consumo>= 201 and consumo <= 350:
    categoria = "Alto"
    precio_kwh =consumo * 650
    recomendacion = "Considere reducir el uso de electrodomésticos"
elif consumo > 350:
    categoria = "Crítico"
    precio_kwh =consumo * 800
    recomendacion = "Alerta: Consumo excesivo. Revise fugas o desconecte equipos"
else:
    print("consumo no valido")
    exit()
    
print(f"""
===== INFORME DE CONSUMO =====
Categoria: {categoria}
Total a pagar: $ {precio_kwh} 
Recomendación: {recomendacion}
gracias
===============================
""")