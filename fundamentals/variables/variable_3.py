print("\n=== Exercise 3: Multiple Assignment ===")
x, y, z = 10, 20, 30
print(f"x={x}, y={y}, z={z}")

a, b = "hello", "world"
print(f"Before swap: a='{a}', b='{b}'")
a, b = b, a
print(f"After swap:  a='{a}', b='{b}'")