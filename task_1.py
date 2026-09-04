unit_price = 45000
item_count = 3
discount_rate = 0.12
service_fee_rate = 0.05

subtotal = unit_price * item_count
discount_amount = subtotal * discount_rate
discounted_subtotal = subtotal - discount_amount
service_fee_amount = discounted_subtotal * service_fee_rate
total_price = discounted_subtotal + service_fee_amount

print("="*30)
print(f'Items: {item_count} x {unit_price:,.2f}')
print(f'Subtotal: {subtotal:,.2f}')
print(f'Discount: -{discount_amount:,.2f} ')
print(f'Service fee: +{service_fee_amount:,.2f} ')
print('-'*30)
print(f'Total: {total_price:,.2f}')
print("="*30)