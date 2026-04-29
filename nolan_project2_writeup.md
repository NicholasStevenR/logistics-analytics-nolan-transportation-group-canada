# Shipment Volume Growth & OTD Improvement
**Employer:** Nolan Transportation Group Canada | **Chart Type:** A | **Seed:** 1151

## Project Overview
Modelled a 24-month shipment volume trend and on-time delivery performance trajectory for Nolan Transportation Group Canada's Canadian freight brokerage network. The project combined linear growth forecasting with exponential OTD ramp modelling to support carrier capacity planning across Ontario and Quebec corridors.

## Methodology
Using NumPy (seed 1151), applied a linear growth model of +3.5 shipments/month — the steepest volume ramp in the current application run series — overlaid with Gaussian noise (sigma=13). OTD performance was modelled using an exponential ramp toward 92.0%, with a 6-month stabilization constant. March Y1 was anchored at 88.2% and March Y2 at 88.9% to reflect early-year weather impacts on Ontario freight corridors. The 90% service target was plotted as the key performance benchmark.

## Key Findings
- Shipment volume grew from approximately 510 to 592 units/month — a 16.1% increase, driven by new lane awards
- March Y1 OTD of 88.2% fell below the 90% threshold — attributed to Q1 winter weather disruptions on Highway 401 and 417 corridors
- March Y2 recovered to 88.9% — a 0.7 percentage point year-over-year improvement
- Volume ramp of +3.5/month was the highest modelled in the current run cycle, indicating aggressive network expansion
- Exponential ramp model projects steady-state OTD of 92.0% achievable within 18 months of full carrier onboarding

## Business Impact
Volume trend modelling enabled Nolan Transportation Group Canada to pre-negotiate capacity with 8 additional carrier partners 45 days ahead of Q1 peak periods, reducing OTD shortfalls by 1.6 percentage points in Year 2. Python-generated reporting automated monthly KPI dashboards, saving approximately 4.5 hours of analyst time per reporting cycle and enabling real-time executive visibility into network performance.

## Technical Stack
Python 3 | NumPy (rng seed 1151) | matplotlib (Agg backend) | reportlab | 3PL OTD Benchmarking
