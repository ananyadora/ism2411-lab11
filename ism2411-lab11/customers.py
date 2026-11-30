# Exercise 1
print("--- Exercise 1: One customer ---")
customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00,
}

print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

# Exercise 2

print("\n--- Exercise 2: Update and add ---")
customer["phone"] = "813-555-0199"
print("After adding phone:", customer)

customer["tier"] = "platinum"
print("After updating tier:", customer)

del customer["email"]
print("After deleting email:", customer)

# Exercise 3: Safe lookup
print("\n--- Exercise 3: Safe lookup ---")
email_lookup = customer.get("email", "no email on file")
print(".get() result:", email_lookup)

try:
    print(customer["email"])
except KeyError as exc:
    print(f"Caught KeyError when using bracket notation for missing key {exc}")

# Exercise 4: Iterate
print("\n--- Exercise 4: Iterate ---")
for key, value in customer.items():
    print(f"{key}: {value}")

# Iterating directly over a dictionary (`for key in customer:`) yields only
# the dictionary's keys—not key-value pairs—so you would need `customer[key]`
# inside the loop to access each associated value.
print("Iterating without .items() yields keys only:")
for key in customer:
    print(key)



