# Requerimientos de Negocio - Business Performance Analytics

## 1. Contexto de la empresa

**NEXA Retail** es una empresa ficticia de comercio minorista especializada en tecnología y electrónica de consumo en España, con datos simulados para el período
**enero de 2023 – diciembre de 2025** (30.000 líneas de venta, 1.000 clientes, 50 productos y 648 objetivos mensuales). Opera en **6 regiones españolas**
(Madrid, Cataluña, Andalucía, Comunidad Valenciana, País Vasco y Galicia) a través de **3 canales** (`E-commerce`, `Physical Stores` y `Marketplace`).

## 2. Reglas económicas (sin IVA)

Todos los importes monetarios se trabajan **sin IVA** para no mezclar ingresos de la empresa con el precio final pagado por el consumidor, y se mide **rentabilidad bruta**
(no beneficio neto empresarial, ya que no se incluyen salarios, alquileres ni gastos generales):

- **Ingresos netos (`Revenue`):** `Quantity * UnitPrice * (1 - discount_pct)`, donde `discount_pct` es un decimal entre `0.00` y `0.25`.
- **Coste de mercancía (`COGS`):** `Quantity * UnitCost`.
- **Beneficio bruto (`Gross Profit`):** `Revenue - COGS`.
- **Margen bruto (`Gross Margin %`):** `Gross Profit / Revenue` (manejando división por cero de forma segura).

En cada línea de venta se conservan el precio unitario y el coste unitario vigentes en el momento de la compra para reflejar la rentabilidad histórica real.

## 3. Preguntas clave del negocio (Business Questions)

- **Rentabilidad y categorías:** ¿Qué categorías (`Computers`, `Smartphones`, `Audio`, `Accessories`, `Smart Home`) y productos generan más ingresos netos y cuál es su margen bruto real?
- **Impacto de descuentos y costes:** ¿Cómo erosionan los descuentos y las variaciones de coste unitario el margen bruto, incluso cuando crecen las ventas?
- **Cumplimiento de objetivos:** ¿Qué regiones y canales cumplen o no cumplen los objetivos comerciales mensuales (`FACT_TARGETS`) y en qué meses se concentran los desvíos?
- **Estacionalidad:** ¿Cómo cambian el volumen de ventas y la rentabilidad en picos como noviembre (Black Friday) y diciembre (Navidad) frente a valles como agosto?
- **Clientes y recurrencia:** ¿Qué proporción de ingresos proviene de clientes recurrentes frente a ocasionales, cómo evoluciona el ticket promedio (`order_id`) y qué nivel de concentración existe en los clientes de mayor valor?

## 4. Escenarios de negocio previstos en la simulación

El modelo debe permitir detectar mediante SQL y DAX situaciones coherentes de negocio:

1. **Erosión de márgenes:** categorías o promociones con mayor volumen pero menor margen por descuentos o costes.
2. **Concentración de clientes:** peso relevante de un grupo reducido de clientes en los ingresos.
3. **Bajo rendimiento regional:** regiones que no alcanzan sus objetivos comerciales en determinados períodos.
4. **Incremento de costes:** variaciones controladas en el coste unitario que presionan el margen.
5. **Estacionalidad:** picos en noviembre y diciembre, repunte moderado en enero y menor actividad en agosto.
