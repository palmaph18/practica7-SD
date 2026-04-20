import requests

# Endpoint /hola
def consultar_hola():
    nombre_usuario= input("Nombre del usuario: ")
    url= "http://localhost:5000/hola"

    params= {
        "nombre": nombre_usuario
    } #Arma la URL y codifica los espacios

    try:
        respuesta= requests.get(url, params=params) # Metodo GET de HTTP: Leer o pedir informacion al servidor

        if respuesta.status_code == 200:
            datos= respuesta.json()
            print(f"Respuesta del servidor: {datos['mensaje']}")
        else:
            print(f"Error del servidor: {respuesta.status_code}")
    except requests.exceptions.ConnectionError:
        print("Error: No se conecto al servidor")

# Endpoint /clima
def consultar_clima():
    url="http://localhost:5000/clima"

    try:
        respuesta= requests.get(url)

        if respuesta.status_code == 200:
            datos= respuesta.json()
            # Se navega por el JSON anidado como si fuera diccionario de Python
            ciudad= datos["ciudad"]
            temp= datos["clima"]["temp"]
            estado= datos["clima"]["estado"]
            humedad= datos["clima"]["humedad"]
            
            print(f"El clima en {ciudad} es {estado} con {temp}°C y {humedad}% de humedad.")
        else:
            print(f"Error del servidor: {respuesta.status_code}")
    except requests.exceptions.ConnectionError:
        print("Error: No se conecto con el servidor")

# Endpoint /hola via POST
def enviar_post():
    nombre_usuario= input("Nombre del usuario (via POST): ")
    url= "http://localhost:5000/hola"

    payload= {
        "nombre": nombre_usuario
    }

    try:
        respuesta= requests.post(url, json= payload) # Metodo POST de HTTP: Es enviar, crear o procesar, los datos viajan en el cuerpo de la peticion

        if respuesta.status_code == 200:
            datos= respuesta.json()
            print(f"Respuesta del servidor: {datos['mensaje']}")
        else:
            print(f"Error del servidor: {respuesta.status_code}")
    except requests.exceptions.ConnectionError:
        print("Error: No se conecto con el servidor")


if __name__== "__main__":
    consultar_hola()
    consultar_clima()
    enviar_post()