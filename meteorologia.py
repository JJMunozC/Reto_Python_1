import requests
import math
import matplotlib.pyplot as plt
import sys

url = "https://archive-api.open-meteo.com/v1/archive"
parametros = {
    "latitude": 37.7796,
    "longitude": -3.7849,
    "start_date": "2025-01-01",
    "end_date": "2025-01-31",
    "daily": "temperature_2m_mean,temperature_2m_max,temperature_2m_min",
    "timezone": "Europe/Madrid",
}
try:
    respuesta = requests.get(url, params=parametros, timeout=30)
    respuesta.raise_for_status()
    datos = respuesta.json()
except requests.exceptions.Timeout as error:
    print(f"La solicitud a la API agotó el tiempo de espera: {error}")
    sys.exit(1)
except requests.exceptions.ConnectionError as error:
    print(f"No se pudo establecer conexión con la API: {error}")
    sys.exit(1)
except requests.exceptions.HTTPError as error:
    codigo = error.response.status_code if error.response is not None else "desconocido"
    print(f"La API respondió con un error HTTP ({codigo}): {error}")
    sys.exit(1)
except requests.exceptions.RequestException as error:
    print(f"Se produjo un error al realizar la petición a la API: {error}")
    sys.exit(1)

if "daily" not in datos:
    print("La respuesta de la API no contiene la clave 'daily'.")
    sys.exit(1)

temperaturas_medias = datos['daily']["temperature_2m_mean"]
temperaturas_maximas = datos['daily']["temperature_2m_max"]
temperaturas_minimas = datos['daily']["temperature_2m_min"]
fechas = datos['daily']['time']

media_temperaturas_medias = round(sum(temperaturas_medias) / len(temperaturas_medias), 1)
media_temperaturas_maximas = round(sum(temperaturas_maximas) / len(temperaturas_maximas), 1)
media_temperaturas_minimas = round(sum(temperaturas_minimas) / len(temperaturas_minimas), 1)

mediana_temperaturas_medias = sorted(temperaturas_medias)[len(temperaturas_medias) // 2]
mediana_temperaturas_maximas = sorted(temperaturas_maximas)[len(temperaturas_maximas) // 2]
mediana_temperaturas_minimas = sorted(temperaturas_minimas)[len(temperaturas_minimas) // 2]

mayor_temperatura_media, menor_temperatura_media = max(temperaturas_medias), min(temperaturas_medias)
mayor_temperatura_maxima, menor_temperatura_maxima = max(temperaturas_maximas), min(temperaturas_maximas)
mayor_temperatura_minima, menor_temperatura_minima = max(temperaturas_minimas), min(temperaturas_minimas)

rango_temperatura_media = mayor_temperatura_media - menor_temperatura_media
rango_temperatura_maxima = mayor_temperatura_maxima - menor_temperatura_maxima
rango_temperatura_minima = mayor_temperatura_minima - menor_temperatura_minima

varianza_temperaturas_medias = round(sum((temperatura - media_temperaturas_medias) ** 2 for temperatura in temperaturas_medias) / len(temperaturas_medias), 1)
varianza_temperaturas_maximas = round(sum((temperatura - media_temperaturas_maximas) ** 2 for temperatura in temperaturas_maximas) / len(temperaturas_maximas), 1)
varianza_temperaturas_minimas = round(sum((temperatura - media_temperaturas_minimas) ** 2 for temperatura in temperaturas_minimas) / len(temperaturas_minimas), 1)

desviacion_tipica_temperaturas_medias = round(math.sqrt(varianza_temperaturas_medias), 1)
desviacion_tipica_temperaturas_maximas = round(math.sqrt(varianza_temperaturas_maximas), 1)
desviacion_tipica_temperaturas_minimas = round(math.sqrt(varianza_temperaturas_minimas), 1)

temperaturas_medias_con_fecha = dict(zip(fechas, temperaturas_medias))
primera_semana = list(temperaturas_medias_con_fecha.items())[:7]
segunda_quincena = list(temperaturas_medias_con_fecha.items())[15:]

variacion_temperatura = [round(abs(temperaturas_medias[i] - temperaturas_medias[i - 1]), 1) for i in range(1, len(temperaturas_medias))]
mayor_aumento = max(variacion_temperatura)
mayor_descenso = min(variacion_temperatura)

media_movil = [round(sum(temperaturas_medias[max(0, i - 2): i + 1]) / len(temperaturas_medias[max(0, i - 2): i + 1]), 1) for i in range(len(temperaturas_medias))]

semanas_medias = [temperaturas_medias[i:i + 7] for i in range(0, len(temperaturas_medias), 7)]
medias_semanales = [round(sum(semana) / len(semana), 1) for semana in semanas_medias]
semanas_maximas = [temperaturas_maximas[i:i + 7] for i in range(0, len(temperaturas_maximas), 7)]
semanas_minimas = [temperaturas_minimas[i:i + 7] for i in range(0, len(temperaturas_minimas), 7)]
maximas_semanales = [round(sum(semana) / len(semana), 1) for semana in semanas_maximas]
minimas_semanales = [round(sum(semana) / len(semana), 1) for semana in semanas_minimas]

