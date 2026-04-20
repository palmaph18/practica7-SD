import requests

url = "http://localhost:5000/hola"

respuesta = requests.get(url)

if respuesta.status_code == 200:        # 200	OK (todo bien)
    datos = respuesta.json()
    print("Respuesta del servidor:", datos["mensaje"])
else:
    print("Error al contactar el servidor:", respuesta.status_code)
