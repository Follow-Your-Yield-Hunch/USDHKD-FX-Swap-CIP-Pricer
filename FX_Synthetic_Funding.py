import pandas as pd
spot_HKDUSD = 7.785
hibor_3m = 0.038
sofr_3m = 0.043
days = 90

theoretical_forward = spot_HKDUSD * (1+ (hibor_3m * days / 365)) / (1 + (sofr_3m * days / 360))
theoretical_pips = (theoretical_forward - spot_HKDUSD) * 10000

market_pips = -135.0
market_forward = spot_HKDUSD + (market_pips / 10000)

repayment_USD = spot_HKDUSD / market_forward
HKD_interest_multiplier = (1 + (hibor_3m * days / 365))
USD_interest_cost_period = HKD_interest_multiplier - 1
implied_USD_rate = USD_interest_cost_period * days / 360

basis_bps = (implied_USD_rate - sofr_3m) * 1 * 10000

print("=== Treasury Desk: Direct USD Borrowing vs. Synthetic FX Swap Funding ===")
print(f"CIP Theoretical Swap Points:   {theoretical_pips:+.1f} pips (Theoretical Fwd: {theoretical_forward:.4f})")
print(f"Market Quoted Swap Points:     {market_pips:+.1f} pips (Market Fwd: {market_forward:.4f})")
print(f"Direct USD Borrowing (SOFR):   {sofr_3m*100:.3f}%")
print(f"Synthetic USD via FX Swap:     {implied_USD_rate *100:.3f}%")
print(f"Cross-Currency Basis Spread:   {basis_bps:+.1f} bps")