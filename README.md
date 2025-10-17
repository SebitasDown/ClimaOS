# 🌦️ ClimaSimple - Consulta del Clima en Tiempo Real

Aplicación en Python que consulta el clima actual de cualquier ciudad del mundo utilizando APIs gratuitas de Open-Meteo.

## 📋 Descripción

Script interactivo que permite obtener información meteorológica en tiempo real de cualquier ciudad. Utiliza geocodificación para convertir nombres de ciudades en coordenadas y luego consulta el clima actual con descripciones visuales mediante emojis.

## 🛠️ Tecnologías

- **Python 3.x** 🐍
- **requests** (Librería HTTP)
- **Open-Meteo API** (Geocoding + Weather)

## 📂 Estructura del Proyecto

    📦 clima-simple/
    └── 📄 ClimaSimple.py

## ⚙️ Instalación

### 1️⃣ Instalar dependencias

    pip install requests

### 2️⃣ Ejecutar aplicación

    python ClimaSimple.py

## 🎯 Funcionalidades

### 🌍 Geocodificación
- ✅ Convierte nombre de ciudad en coordenadas (latitud/longitud)
- ✅ Búsqueda en español
- ✅ Validación de ciudades existentes

### 🌡️ Consulta de Clima
- ✅ Temperatura actual en °C
- ✅ Código de condición meteorológica
- ✅ Descripción visual con emojis
- ✅ Datos en tiempo real

### 🎨 Interfaz Amigable
- ✅ Emojis descriptivos para cada condición climática
- ✅ Formato de salida claro y visual
- ✅ Manejo de errores con mensajes informativos

## 💡 Ejemplo de Uso

### Entrada:

    🌍 Ingrese el nombre de la ciudad: Medellín

### Salida:

    📍 Ciudad: Medellín
    🌡️ Temperatura: 22°C
    ☁️ Clima: Parcialmente nublado ⛅

### Otro ejemplo:

    🌍 Ingrese el nombre de la ciudad: Tokio

    📍 Ciudad: Tokyo
    🌡️ Temperatura: 15°C
    ☁️ Clima: Despejado ☀️

## 🌤️ Condiciones Climáticas Soportadas

| Código | Condición                    | Emoji |
|--------|------------------------------|-------|
| 0      | Despejado                    | ☀️    |
| 1      | Mayormente despejado         | 🌤️    |
| 2      | Parcialmente nublado         | ⛅    |
| 3      | Nublado                      | ☁️    |
| 45     | Niebla                       | 🌫️    |
| 48     | Niebla con escarcha          | 🌫️❄️  |
| 51     | Llovizna ligera              | 🌦️    |
| 61     | Lluvia                       | 🌧️    |
| 71     | Nieve                        | ❄️    |
| 95     | Tormenta eléctrica           | ⛈️    |

## 🔧 Funciones Principales

### 📍 obtener_coordenadas(ciudad)

Obtiene latitud, longitud y nombre oficial de una ciudad.

    def obtener_coordenadas(ciudad):
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        parametros = {"name": ciudad, "count": 1, "language": "es"}
        resp = requests.get(geo_url, params=parametros)
        
        if resp.status_code == 200 and "results" in resp.json():
            datos = resp.json()["results"][0]
            return datos["latitude"], datos["longitude"], datos["name"]
        return None, None, None

**Parámetros:**
- `ciudad` (str): Nombre de la ciudad a buscar

**Retorna:**
- `tuple`: (latitud, longitud, nombre_oficial) o (None, None, None) si no se encuentra

### 🌡️ obtener_clima(lat, lon)

Consulta el clima actual usando coordenadas geográficas.

    def obtener_clima(lat, lon):
        clima_url = "https://api.open-meteo.com/v1/forecast"
        parametros = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": True
        }
        resp = requests.get(clima_url, params=parametros)
        
        if resp.status_code == 200:
            return resp.json().get("current_weather", None)
        return None

**Parámetros:**
- `lat` (float): Latitud de la ubicación
- `lon` (float): Longitud de la ubicación

**Retorna:**
- `dict`: Datos del clima actual (temperatura, código meteorológico)

## 🌐 APIs Utilizadas

### 1. Open-Meteo Geocoding API

**Endpoint:** `https://geocoding-api.open-meteo.com/v1/search`

**Parámetros:**
- `name`: Nombre de la ciudad
- `count`: Número de resultados (1)
- `language`: Idioma de respuesta (es)

### 2. Open-Meteo Weather API

**Endpoint:** `https://api.open-meteo.com/v1/forecast`

**Parámetros:**
- `latitude`: Latitud de la ubicación
- `longitude`: Longitud de la ubicación
- `current_weather`: true (para obtener clima actual)

## 📊 Flujo de Ejecución

    Usuario ingresa ciudad
           ↓
    obtener_coordenadas(ciudad)
           ↓
    Geocoding API → lat, lon, nombre
           ↓
    obtener_clima(lat, lon)
           ↓
    Weather API → temperatura, código
           ↓
    Decodificar código → descripción con emoji
           ↓
    Mostrar resultado formateado

## ✨ Características Técnicas

### Manejo de Errores
- ✅ Validación de código de estado HTTP (200)
- ✅ Verificación de existencia de ciudad
- ✅ Manejo de respuestas vacías
- ✅ Mensajes de error descriptivos

### Buenas Prácticas
- ✅ Funciones modulares y reutilizables
- ✅ Uso de diccionarios para mapeo de códigos
- ✅ Método `.get()` para evitar KeyErrors
- ✅ Comentarios explicativos en el código
- ✅ Nombres de variables descriptivos

## 🚀 Mejoras Futuras

- [ ] Agregar pronóstico extendido (7 días)
- [ ] Mostrar velocidad y dirección del viento
- [ ] Agregar humedad y presión atmosférica
- [ ] Implementar búsqueda por código postal
- [ ] Guardar historial de consultas
- [ ] Crear interfaz gráfica con tkinter
- [ ] Agregar gráficos de temperatura
- [ ] Soporte para múltiples idiomas
- [ ] Notificaciones de alertas meteorológicas
- [ ] Comparación entre múltiples ciudades

## 🎓 Conceptos Aplicados

- **APIs REST**: Consumo de servicios web
- **Geocodificación**: Conversión de nombres a coordenadas
- **Manejo de JSON**: Procesamiento de respuestas
- **Diccionarios**: Mapeo de códigos a descripciones
- **Funciones**: Modularización del código
- **Validación de datos**: Verificación de respuestas

## 🌍 Ciudades de Ejemplo

Prueba con estas ciudades:

- 🇨🇴 Medellín, Bogotá, Cartagena
- 🇺🇸 New York, Los Angeles, Miami
- 🇯🇵 Tokyo, Osaka, Kyoto
- 🇫🇷 Paris, Lyon, Marseille
- 🇪🇸 Madrid, Barcelona, Valencia
- 🇬🇧 London, Manchester, Liverpool
- 🇧🇷 São Paulo, Rio de Janeiro
- 🇦🇷 Buenos Aires, Córdoba

## 💻 Requisitos del Sistema

- Python 3.6 o superior
- Conexión a Internet activa
- Librería requests instalada

## 👨‍💻 Información del Desarrollador

**Nombre:** SebitasDown  
**GitHub:** @SebitasDown  
**Proyecto:** ClimaSimple - Weather App

## 📄 Licencia

Proyecto educativo - Código abierto para aprendizaje

---

**Desarrollado con 💙 Python y 🌦️ pasión por el clima**
