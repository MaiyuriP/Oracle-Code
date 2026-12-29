# Simple Energy Savings Calculator - Go Green Challenge

old_bulb_watts = 60
led_bulb_watts = 10
hours_per_day = 5
cost_per_kwh = 7.50  # INR

# Calculate daily energy saved in kWh
watts_saved = old_bulb_watts - led_bulb_watts
kwh_saved_daily = (watts_saved * hours_per_day) / 1000

# Calculate yearly savings
yearly_kwh_saved = kwh_saved_daily * 365
yearly_money_saved = yearly_kwh_saved * cost_per_kwh

print("=== LED Upgrade Savings ===")
print("Energy Saved per Year:", round(yearly_kwh_saved, 2), "kWh")
print("Money Saved per Year: Rs.", round(yearly_money_saved, 2))


