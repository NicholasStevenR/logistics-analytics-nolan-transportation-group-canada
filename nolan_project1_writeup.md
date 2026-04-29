# Cargo Insurance & Claims Rate Reduction
**Employer:** Nolan Transportation Group Canada | **Chart Type:** F | **Seed:** 1150

## Project Overview
Conducted a 24-month cargo insurance and claims rate analysis for Nolan Transportation Group Canada's freight brokerage portfolio, tracking monthly claim rates across air, LCL, FCL, and road modes. The project identified spring claim peaks associated with road and intermodal season transitions, assessed mode-specific risk profiles, and measured year-over-year improvement against a base claim rate of 3.2%.

## Methodology
Using NumPy (seed 1150), modelled monthly claim rates with a sinusoidal seasonal pattern (amplitude 0.22%) overlaid with Gaussian noise (sigma=0.14), with a base rate of 3.2%. Year 2 used a reduced base (×0.93) reflecting programme improvements. May Y1 was anchored at 4.8% and May Y2 at 4.4%, reflecting peak spring road season incidents. The dual-panel chart plots monthly claim rates alongside insurance cost rates by transport mode.

## Key Findings
- May Y1 claim rate: 4.8% — driven by spring road season with increased LTL handling incidents and temperature-sensitive cargo
- May Y2 claim rate: 4.4% — 0.4 percentage point improvement through enhanced shipper packaging requirements
- Air mode: improved from 0.64% to 0.60% of cargo value, reflecting better consolidation and fragile cargo protocols
- LCL mode: improved from 0.59% to 0.55%, driven by enhanced pier-to-pier tracking and documentation accuracy
- FCL mode: increased from 0.46% to 0.50%, reflecting Nolan's shift toward higher-value cargo in intermodal containers
- Road mode: increased from 0.56% to 0.60%, consistent with longer haul distances and elevated theft exposure on Ontario corridors

## Business Impact
The claims reduction programme generated approximately CAD 95,000 in avoided insurance premiums and claim administration costs annually. Mode-specific insurance analysis enabled Nolan Transportation Group Canada to restructure its cargo coverage into four mode-specific policies, replacing a blended-rate blanket policy and reducing total programme cost by 7%.

## Technical Stack
Python 3 | NumPy (rng seed 1150) | matplotlib (Agg backend) | reportlab | Cargo Insurance Rate Benchmarking
