# Este script genera los 3 canales (E-commerce, Physical Stores, Marketplace)

import pandas as pd
from config import RAW_DATA_DIR, CHANNELS_CONFIG


def generate_channels() -> pd.DataFrame:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    rows = [
        {
            "channel_id": cfg["channel_id"],
            "channel_name": cfg["channel_name"],
            "channel_type": cfg["channel_type"],
            "demand_weight": cfg["demand_weight"],
        }
        for cfg in CHANNELS_CONFIG
    ]

    df_channels = pd.DataFrame(rows)
    output_path = RAW_DATA_DIR / "channels.csv"
    df_channels.to_csv(output_path, index=False)
    print(
        f"[OK] channels.csv generado con {len(df_channels)} registros en {output_path}"
    )
    return df_channels


if __name__ == "__main__":
    generate_channels()
