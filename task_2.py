given_days = 14
kept_days = 23
daily_fine = 500
book_price = 85000
fine_cap_rate = 0.5

overdue_days = kept_days - given_days
raw_fine = overdue_days * daily_fine
fine_cap = book_price * fine_cap_rate
final_fine = min(fine_cap, raw_fine)


print(f"Loan period: {given_days} days")
print(f"Kept for: {kept_days} days")
print(f"Overdue: {overdue_days} days")
print(f"Raw fine: {raw_fine:,.2f}")
print(f"Fine cap: {fine_cap:,.2f}")
print(f"Final fine: {final_fine:,.2f}")