# Este script generará los 50 productos con nombres realistas por categoria,
# precios terminados en .99 o .00, costes coherentes con el margen definido y
# fechas de lanzamiento controladas (antes de 2023 y durante 2023-2024).

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from config import RANDOM_SEED, RAW_DATA_DIR, CATEGORIES_CONFIG

PRODUCT_TEMPLATES = {
    "Computers": [
        "Ultrabook Pro 14",
        "WorkStation Laptop 16",
        "AirBook Slim 13",
        "Gaming Rig X15",
        "OfficeMate Desktop",
        "MiniPC Core i7",
        "CreatorBook 15 OLED",
        "EduBook 14",
        "ProTower Z9",
        "FlexTab 2-in-1 13",
    ],
    "Smartphones": [
        "NexaPhone 15 Pro",
        "NexaPhone 15",
        "NexaPhone Lite 5G",
        "GalaxyEdge S24",
        "NovaFold Z",
        "Pixelia 8 Pro",
        "RedmiNote Max",
        "AetherPhone SE",
        "TabPro 11 WiFi",
        "TabMini 8.5",
    ],
    "Audio": [
        "Studio ANC Headphones",
        "SportBuds Wireless",
        "SoundBar Cinema 2.1",
        "PocketSpeaker Mini",
        "HiFi Over-Ear Pro",
        "Podcast Mic USB-C",
        "PartyBoom Bluetooth",
        "TrueBuds Lite",
        "Gaming Headset 7.1",
        "SmartSpeaker Voice",
    ],
    "Accessories": [
        "Mechanical Keyboard RGB",
        "Ergonomic Wireless Mouse",
        "USB-C Hub 7-in-1",
        "GaN Fast Charger 65W",
        "Braided USB-C Cable 2m",
        "Laptop Stand Aluminum",
        "4K Webcam Pro",
        "27-inch Monitor Arm",
        "PowerBank 20000mAh",
        "Wireless Charging Pad",
        "15.6 Laptop Sleeve",
        "HDMI 2.1 Ultra Cable",
    ],
    "Smart Home": [
        "Indoor Security Cam 2K",
        "Smart WiFi Plug 4-Pack",
        "Robot Vacuum LiDAR",
        "Smart Thermostat Pro",
        "RGB Smart Bulb Kit",
        "Video Doorbell Wireless",
        "Air Quality Monitor",
        "Smart Lock Keypad",
    ],
}


def generate_products() -> pd.DataFrame:
    rng = np.random.default_rng(RANDOM_SEED)
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    rows = []
    product_id = 1

    for category, cfg in CATEGORIES_CONFIG.items():
        names = PRODUCT_TEMPLATES[category]
        min_p, max_p = cfg["price_range"]
        min_m, max_m = cfg["margin_range"]
        suppliers = cfg["suppliers"]

        for idx in range(cfg["count"]):
            # Precio unitario realista (sin IVA)
            raw_price = rng.uniform(min_p, max_p)
            unit_price = round(np.floor(raw_price) + 0.99, 2)

            # Margen bruto objetivo y coste unitario derivado
            target_margin = rng.uniform(min_m, max_m)
            unit_cost = round(unit_price * (1 - target_margin), 2)

            # 80% de productos lanzados antes de 2023 y 20% durante 2023-2024
            if rng.random() < 0.8:
                days_offset = int(rng.integers(0, 365))
                launch_date = (
                    datetime(2022, 1, 1) + timedelta(days=days_offset)
                ).strftime("%Y-%m-%d")
            else:
                days_offset = int(rng.integers(0, 600))
                launch_date = (
                    datetime(2023, 1, 15) + timedelta(days=days_offset)
                ).strftime("%Y-%m-%d")

            rows.append(
                {
                    "product_id": product_id,
                    "product_name": names[idx],
                    "category": category,
                    "unit_price": unit_price,
                    "unit_cost": unit_cost,
                    "supplier": str(rng.choice(suppliers)),
                    "launch_date": launch_date,
                }
            )
            product_id += 1

    df_products = pd.DataFrame(rows)
    output_path = RAW_DATA_DIR / "products.csv"
    df_products.to_csv(output_path, index=False)
    print(
        f"[OK] products.csv generado con {len(df_products)} registros en {output_path}"
    )
    return df_products


if __name__ == "__main__":
    generate_products()
