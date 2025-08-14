import random
import json
from collections import deque
import requests
from logger import setup_simple_logger

logger = setup_simple_logger()

try:
    url = "https://api.coinlore.net/api/tickers/"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    lista_Cryptos = data['data']
    logger.info(f"API: Obtenidas {len(lista_Cryptos)} criptomonedas")
except requests.exceptions.RequestException as e:
    logger.error(f"Error conectando a la API: {e}")
    # Crear datos de fallback para que el programa siga funcionando
    data = {'data': []}
    lista_Cryptos = []
except Exception as e:
    logger.error(f"Error inesperado: {e}")
    data = {'data': []}
    lista_Cryptos = []

colaPrecios = deque()
listPrecios = data['data']
colaPrecios = deque()

try:
    for precios in listPrecios:
        colaPrecios.append(precios['price_usd'])
except Exception as e:
    logger.error(f"Error procesando precios: {e}")

colaNombre = deque 

colaNombre = deque()
try:
    for nombre in listPrecios:
        colaNombre.append(nombre['name'])
except Exception as e:
    logger.error(f"Error procesando nombres: {e}")

colaTransacciones = deque()
historialTX = deque()