# Diccionario de Datos - Star Schema Model

## 1. Datasets de origen (simulados en Python, 2023–2025)

- `customers.csv` (~1.000 registros): `customer_id` (PK), `age`, `city`, `segment`, `signup_date`.
- `products.csv` (50 registros): `product_id` (PK), `product_name`, `category` (`Computers`, `Smartphones`, `Audio`, `Accessories`, `Smart Home`), `unit_price`, `unit_cost`, `supplier`, `launch_date`.
- `regions.csv` (6 registros): `region_id` (PK), `autonomous_community`, `commercial_region`.
- `channels.csv` (3 registros): `channel_id` (PK), `channel_name` (`E-commerce`, `Physical Stores`, `Marketplace`), `channel_type`.
- `sales.csv` (~30.000 líneas de venta): `sale_id` (PK), `order_id`, `order_date`, `customer_id` (FK), `product_id` (FK), `region_id` (FK), `channel_id` (FK), `quantity`, `unit_price`, `discount_pct`, `unit_cost`.
- `targets.csv` (648 registros = 36 meses × 6 regiones × 3 canales): `target_id` (PK), `target_month` (primer día del mes), `region_id` (FK), `channel_id` (FK), `target_revenue`, `target_growth_pct`.

## 2. Modelo estrella para Power BI

- **Tablas de hechos:**
  - `FACT_SALES`: tabla central de líneas de venta (con `order_id` para agrupar pedidos y calcular ticket promedio).
  - `FACT_TARGETS`: tabla de objetivos comerciales mensuales por región y canal.
- **Tablas de dimensiones:** `DIM_DATE`, `DIM_CUSTOMER`, `DIM_PRODUCT`, `DIM_REGION`, `DIM_CHANNEL`.
- **Regla de modelado:** `FACT_TARGETS` **no** se conecta directamente a `FACT_SALES`; ambas se relacionan a través de las dimensiones compartidas (`DIM_DATE`, `DIM_REGION` y `DIM_CHANNEL`) para evitar relaciones ambiguas y doble conteo.
