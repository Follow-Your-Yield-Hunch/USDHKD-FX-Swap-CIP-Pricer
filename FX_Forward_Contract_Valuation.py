spot_HKDUSD = 7.7850
sofr_1m = 0.0393302
hibor_1m = 0.0353000
days = 30 

unbiased_forward_HKDUSD = spot_HKDUSD * (1 + sofr_1m * (days / 360)) / (1 + hibor_1m * (days / 360))
swap_point_pips = (unbiased_forward_HKDUSD - spot_HKDUSD) * 10000
print("Spot Rate of HKD/USD: ", spot_HKDUSD)
print("Forward Rate of HKD/USD: ", unbiased_forward_HKDUSD)
print("swap_point_pips: ", swap_point_pips)

if swap_point_pips > 0:
    print("The forward rate is higher than the spot rate, indicating a premium.")
else:
    print("The forward rate is lower than the spot rate, indicating a discount.")

# Assume Bank A enter the forward contract to buy USD and sell HKD at the forward rate calculated above. The notional amount of the contract is 1,000,000 USD
notional_amount_usd = 1000000
notional_amount_hkd = notional_amount_usd * spot_HKDUSD

# Unfortunately after 3 months, the interest rate does not move with expectations, and the forward price is affected as well.
spot_HKDUSD_after_initiation = 7.8050
hibor_after_initiation = 0.0420
sofr_after_initiation = 0.0380
days_remaining = 90

New_Forward_HKDUSD = (spot_HKDUSD_after_initiation *
                      (1 + sofr_after_initiation * (days / 360)) /
                      (1 + hibor_after_initiation * (days / 360)))

print("New Forward Rate of HKD/USD after initiation: ", New_Forward_HKDUSD)

discount_rate_3_months = 1 + 0.0420 * (days_remaining / 360)
mtm_value = (New_Forward_HKDUSD - unbiased_forward_HKDUSD) * notional_amount_usd / discount_rate_3_months
mtm_value_hkd = mtm_value * spot_HKDUSD
print(f"Forward Spread per USD:       {(New_Forward_HKDUSD - unbiased_forward_HKDUSD)*10000:+.1f} pips")
print(f"MTM Value of the Forward Contract (HKD):      HKD {mtm_value_hkd:,.2f}")


