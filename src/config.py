# Archivo "cerebro" de configuración del proyecto. Se define la semilla,
# las rutas, las categorias, los multiplicadores mensuales.

from pathlib import Path

# Reproducibilidad
RANDOM_SEED = 42

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

# Período de simulación (3 años completos)
START_DATE = "2023-01-01"
END_DATE = "2025-12-31"

# Volúmenes objetivo
NUM_PRODUCTS = 50
NUM_CUSTOMERS = 1000
NUM_SALES_LINES = 30000

# Regiones españolas y pesos de demandas (donde Madrid y Cataluña lideran en volumen)
REGIONS_CONFIG = [
    {
        "region_id": 1,
        "region_name": "Madrid",
        "zone": "Centro",
        "demand_weight": 0.28,
        "target_factor": 1.00,
    },
    {
        "region_id": 2,
        "region_name": "Cataluña",
        "zone": "Noreste",
        "demand_weight": 0.25,
        "target_factor": 1.00,
    },
    {
        "region_id": 3,
        "region_name": "Andalucía",
        "zone": "Sur",
        "demand_weight": 0.17,
        "target_factor": 1.05,
    },  # Escenario 3: objetivo exigente -> bajo rendimiento
    {
        "region_id": 4,
        "region_name": "Comunidad Valenciana",
        "zone": "Levante",
        "demand_weight": 0.13,
        "target_factor": 0.98,
    },
    {
        "region_id": 5,
        "region_name": "País Vasco",
        "zone": "Norte",
        "demand_weight": 0.10,
        "target_factor": 0.95,
    },
    {
        "region_id": 6,
        "region_name": "Galicia",
        "zone": "Noroeste",
        "demand_weight": 0.07,
        "target_factor": 0.96,
    },
]

# Canales comerciales
CHANNELS_CONFIG = [
    {
        "channel_id": 1,
        "channel_name": "E-commerce",
        "channel_type": "Online",
        "demand_weight": 0.48,
    },
    {
        "channel_id": 2,
        "channel_name": "Physical Stores",
        "channel_type": "Offline",
        "demand_weight": 0.34,
    },
    {
        "channel_id": 3,
        "channel_name": "Marketplace",
        "channel_type": "Third-Party",
        "demand_weight": 0.18,
    },
]

# Categorías de productos: distribución, rango de precios (sin IVA) y margen bruto esperado
CATEGORIES_CONFIG = {
    "Computers": {
        "count": 10,
        "price_range": (550.0, 1450.0),
        "margin_range": (0.14, 0.22),
        "suppliers": ["TechCore Europe", "NovaCompute", "IberiaDist Tech"],
        "demand_weight": 0.16,
    },
    "Smartphones": {
        "count": 10,
        "price_range": (320.0, 1050.0),
        "margin_range": (0.12, 0.19),
        "suppliers": ["MobiGlobal", "NovaCompute", "EuroTel Supply"],
        "demand_weight": 0.22,
    },
    "Audio": {
        "count": 10,
        "price_range": (45.0, 260.0),
        "margin_range": (0.26, 0.36),
        "suppliers": ["SoundWave B2B", "AudioDirect", "IberiaDist Tech"],
        "demand_weight": 0.22,
    },
    "Accessories": {
        "count": 12,
        "price_range": (15.0, 85.0),
        "margin_range": (0.38, 0.52),
        "suppliers": ["PeriTech", "Cable & Co", "IberiaDist Tech"],
        "demand_weight": 0.26,
    },
    "Smart Home": {
        "count": 8,
        "price_range": (65.0, 320.0),
        "margin_range": (0.22, 0.32),
        "suppliers": ["DomoSmart EU", "EuroTel Supply", "SoundWave B2B"],
        "demand_weight": 0.14,
    },
}

# Multiplicadores de estacionalidad mensual: reflejan la variación de la demanda a lo largo del año
MONTHLY_SEASONALITY_MULTIPLIERS = {
    1: 1.10,  # Enero: rebajas y liquidación de stock
    2: 0.88,  # Febrero: mes más tranquilo tras las rebajas
    3: 0.94,  # Marzo: inicio de primavera, ligera recuperación
    4: 0.96,  # Abril: Semana Santa y aumento de compras
    5: 1.00,  # Mayo: mes de transición, sin eventos significativos
    6: 1.02,  # Junio: inicio del verano, ligero aumento de demanda
    7: 0.92,  # Julio: mes de vacaciones, menor actividad comercial
    8: 0.78,  # Agosto: Valle de verano, vacaciones y menor actividad comercial
    9: 1.02,  # Septiembre: vuelta a la rutina, ligero aumento de demanda
    10: 1.06,  # Octubre: comienzo del otoño, ligero aumento de demanda
    11: 1.52,  # Noviembre: Black Friday y pre-navidad
    12: 1.42,  # Diciembre: temporada alta por Navidad
}

# Reglas de descuento permitidas (0% a 25% máximo para evitar distorsiones absurdas)
DISCOUNT_LEVELS = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]
