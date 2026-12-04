

print("\n=== Exercise 8: Mini Calculator ===")
price = 29.99
quantity = 3
tax_rate = 0.08
discount = 5.00

subtotal = price * quantity
tax = subtotal * tax_rate
total = subtotal + tax - discount

print(f"Price: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax ({tax_rate*100:.0f}%): ${tax:.2f}")
print(f"Discount: ${discount:.2f}")
print(f"Total: ${total:.2f}")

print("\n=== All exercises completed! ===")
