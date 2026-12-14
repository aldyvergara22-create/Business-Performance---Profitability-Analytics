import pandas as pd
from config import RAW_DATA_DIR, REGIONS_CONFIG


def generate_regions() -> pd.DataFrame:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    rows = [
        {
            "region_id": cfg["region_id"],
            "commercial_region": cfg["region_name"],
            "zone": cfg["zone"],
            "demand_weight": cfg["demand_weight"],
            "target_factor": cfg["target_factor"],
        }
        for cfg in REGIONS_CONFIG
    ]

    df_regions = pd.DataFrame(rows)
    output_path = RAW_DATA_DIR / "regions.csv"
    df_regions.to_csv(output_path, index=False)
    print(f"[OK] regions.csv generado con {len(df_regions)} registros en {output_path}")
    return df_regions


if __name__ == "__main__":
    generate_regions()
