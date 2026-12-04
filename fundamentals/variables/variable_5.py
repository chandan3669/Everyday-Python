print("\n=== Exercise 5: Type Conversion ===")
num_str = "42"
num_int = int(num_str)
num_float = float(num_str)
back_to_str = str(num_int)

print(f"String '42' -> int: {num_int} (Type: {type(num_int).__name__})")
print(f"String '42' -> float: {num_float} (Type: {type(num_float).__name__})")
print(f"Int 42 -> string: '{back_to_str}' (Type: {type(back_to_str).__name__})")
