# USD/HKD FX Swap & Covered Interest Parity (CIP) Simulator

A Python quantitative pricing and valuation framework for **FX Forwards**, **Implied Swap Points**, **Mark-to-Market (MTM) Interest Rate Sensitivity**, and **Synthetic Cross-Currency Funding** under Hong Kong money market conventions.

![FX Swap Curve Dashboard](fx_swap_curve.png)

## Key Financial Modeling Features

1. **Multi-Tenor CIP Forward Curve (`FX_Forward_Graph.py`)**:
   - Models theoretical forward exchange rates and implied swap points across tenors (`1M` to `5Y`) using HKD HIBOR (`ACT/365`) and USD SOFR (`ACT/360`) day-count conventions.
   - Generates a dual-panel dashboard comparing yield curves and forward premium/discount term structures.
2. **FX Forward MTM & Dual-Currency Rate Sensitivity (`fx_mtm_sensitivity.py`)**:
   - Values existing long USD/HKD forward contracts by discounting future payoff differentials $(F_t - K)$ at the domestic HKD risk-free rate.
   - Simulates a 9-scenario shock matrix ($\pm 100\text{ bps}$ independent shocks to HIBOR and SOFR) to quantify dual-currency IR01/PV01 exposure.
3. **Synthetic USD Funding & Cross-Currency Basis (`fx_synthetic_funding.py`)**:
   - Back-solves the implied USD borrowing cost of raising HKD liquidity and executing an FX Swap against quoted market swap points to identify cross-currency basis arbitrage/funding savings against direct SOFR borrowing.

## Project Structure

```text
├── FX_Forward_Graph.py        # Multi-tenor CIP forward curve & dual-panel visualization
├── fx_mtm_sensitivity.py      # Forward contract MTM valuation & HIBOR/SOFR shock matrix
├── fx_synthetic_funding.py    # Implied USD yield & cross-currency basis funding analyzer
└── fx_swap_curve.png          # Executive yield curve & swap points dashboard# Financial-Study-Project---2
