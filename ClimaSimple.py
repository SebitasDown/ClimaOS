import requests

def obtener_coordenadas (ciudad):
    # Obtenemos la API de Open-Meteo Geocoding para obtener la latitud y longitud
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    # Count 1 es para que devuelva las coincidencias si ponemos mas de 1 apareceran mas ciuadades
    parametros = {"name": ciudad, "count": 1, "language": "es"}
    
    # Se manda la informacion al server para obtener lo que deseamos que seria la ciudad 
    resp = requests.get(geo_url, params=parametros)

    data = resp.json()
    if resp.status_code == 200 and data.get("results"):
        datos = resp.json()["results"][0]
        # Nos devuelve los datos que deseamos y los guarda en la variable datos
        return datos ["latitude"], datos["longitude"], datos["name"]
    else:
        print("❌ No se encontro la ciudad")
        return None,None,None

def obtener_clima(lat, lon):
    #Obtenemos la API de Open-Meteo para obtener el clima
    clima_url = "https://api.open-meteo.com/v1/forecast"
    # obtenemos los parametros
    parametros = {
        "latitude" : lat,
        "longitude" : lon,
        "current_weather": True
    }
    # Obtenemos los parametros que serian la latitud y la longitud
    resp = requests.get(clima_url, params=parametros)

    if resp.status_code == 200:
        return resp.json().get("current_weather", None)
    else:
        print("Error al obtener el clima")
        return None

# Este es el programa donde se estan validando ya entradas y se le da info al usuario
ciudad = input ("🌍 Ingrese el nombre de la ciudad: ")

lat, lon, nombre = obtener_coordenadas(ciudad)


# Verificamos que esten todos los parametros para obtener el clima despues de eso lo guardamos en una variable
if lat and lon:
    clima = obtener_clima(lat, lon)
    if clima:
        temperatura = clima["temperature"]
        codigo = clima["weathercode"]


        # Codigos para que se pueda interpretar el clima
        codigos = {
            0: "Despejado ☀️",
            1: "Mayormente despejado 🌤️",
            2: "Parcialmente nublado ⛅",
            3: "Nublado ☁️",
            45: "Niebla 🌫️",
            48: "Niebla con escarcha 🌫️❄️",
            51: "Llovizna ligera 🌦️",
            61: "Lluvia 🌧️",
            71: "Nieve ❄️",
            95: "Tormenta eléctrica ⛈️"
        }
        # Utilizamos get para que no nos salte un error 
        # Ejemplo: 
        """ print(codigos.get(0))  # "Despejado ☀️"
            print(codigos.get(95)) # "Tormenta eléctrica ⛈️"
            print(codigos.get(999)) # "Condición desconocida"  <- no existe la clave 999"""
        descripcion = codigos.get(codigo, "Condicion desconocida")
        print(f"\n📍 Ciudad: {nombre}")
        print(f"🌡️ Temperatura: {temperatura}°C")
        print(f"☁️ Clima: {descripcion}")
    else:
        print("No sepudo obtener el clima")    