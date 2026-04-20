# Web Service usando API RESTful

Este proyecto implementa una arquitectura básica de microservicios utilizando un backend en Python (Flask), un cliente de consola en Python y un cliente web interactivo (Vanilla JavaScript/HTML). 

## Arquitectura del Proyecto

El sistema está compuesto de tres partes:
1. **API RESTful (Servidor):** Expone endpoints mediante métodos HTTP (`GET` y `POST`) para consultar saludos dinámicos y datos climáticos estructurados en formato JSON.
2. **Cliente consola (Frontend):** Consume la API utilizando la libreria `requests`, obteniendo los datos en formato JSON e imprimiendo dichos datos en pantalla.
3. **Cliente Web (Frontend):** Consume la API utilizando `fetch()`, manejando peticiones asíncronas, resolución de promesas y parseo de JSON.

## Tecnologías Utilizadas
* **Backend:** Python 3, Flask, Flask-CORS.
* **Frontend:** HTML5, CSS3, JavaScript Vanilla.
* **Herramientas de Red:** `requests` (para el cliente de consola CLI).

## Instalación y Ejecución

### 1. Preparar el entorno del Servidor
Es necesario contar con Python instalado y agregar las librerías requeridas:
```bash
pip install flask flask-cors requests
```

### 2. Levantar los servicios
Para evitar el problema de CORS (Cross-Origin Resource Sharing) y simular el entorno real de despliegue, es necesario levantar el backend y el frontend en terminales separadas.

1. Terminal 1 (Backend - Puerto 5000): Levanta la API de Flask que procesa la lógica
```bash
python3 holamundoWsServidor.py
```
![Servidor Flask](assets/img_servidor.png)

2. Terminal 2 (Frontend Consola): Consume la API por medio de la terminal
```bash
python3 cliente_cli1.py
```
![Cliente consola](assets/img_cliente_consola.png)

3. Terminal 3 (Fronted - Puerto 8000): Levanta un servidor web estático para la interfaz gráfica
```bash
python3 -m http.server 8000
```
![Cliente web](assets/img_cliente_web.png)

### 3. Para el cliente web
Abre un navegador web y navega a: http://localhost:8000/index.html

