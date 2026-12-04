import pandas as pd

def fx_forward_mtm(notional_usd, strike, spot, hibor, sofr, days):
    forward_price = spot * (1 + (hibor * days / 365)) / (1 + (sofr * days / 360))
    discount_hkd = 1 + hibor * (days / 365)
    mark_to_market_hkd = notional_usd * (forward_price - strike) / (discount_hkd)
    return round(mark_to_market_hkd, 2)

notional = 10000000
strike = 7.7800
spot_initiation = 7.8050
hibor_initiation = 0.0400
sofr_initiation = 0.0420
days = 180

base_mtm = fx_forward_mtm(notional, strike, spot_initiation, hibor_initiation, sofr_initiation, days)
print(f"Base MTM: HKD {base_mtm:,.2f}\n")

shocks = [-0.01, 0, 0.01]
rows = []

for dh in shocks:
    for ds in shocks:
        new_mtm = fx_forward_mtm(notional, strike, spot_initiation, hibor_initiation + dh, sofr_initiation + ds, days)
        pnl_impact = round(new_mtm - base_mtm, 2)
        rows.append({
            "HIBOR Shock (bps)": int(dh * 10000),
            "SOFR Shock (bps)": int(ds * 10000),
            "New MTM (HKD)": f"{new_mtm:,.2f}",
            "PnL Impact (HKD)": f"{pnl_impact:+,.2f}"
        })

sensitivity_df = pd.DataFrame(rows)
print("=== FX Forward Sensitivity (Long USD 10M, 180D) ===")
print(sensitivity_df.to_string(index=False))