# Reflection
#1. In my work, I use bracket notation (d["key"]) when the key must be present and a missing key would point to a bug or damaged data. I use .get("key", default) when a field is optional or may be missing, such as an unverified customer detail or a lookup fallback, and I want to provide a safe default. As a general rule, use brackets when a missing key should cause an immediate error, and use .get() when it is expected to be missing and there is a reasonable fallback.
#2. Adding up totals by region in a dictionary loop works much like using an Excel PivotTable or SUMIF/SUMIFS: both group transactions by a category and total the amounts. Python is more useful for large datasets because it can handle growth without spreadsheet row limits or slow recalculations. It can also run automatically in pipelines and connect directly to other code.

# Exercise 1: One customer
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

# Exercise 2: Update and add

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

# Exercise 5: Lookup table
print("\n--- Exercise 5: Lookup table ---")
tier_discounts = {
    "bronze": 0.0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15,
}

purchase_amount = 200.00
current_tier = customer.get("tier", "bronze")
discount_rate = tier_discounts.get(current_tier, 0.0)
final_price = purchase_amount * (1 - discount_rate)

print(
    f"Tier: {current_tier} | Discount: {discount_rate * 100:.0f}% | "
    f"Final Price: ${final_price:.2f}"
)

# Exercise 6: List of dicts
print("\n--- Exercise 6: List of dicts ---")
customers = [
    {"name": "Alice", "tier": "platinum", "ytd_spend": 1800.00},
    {"name": "Bob", "tier": "silver", "ytd_spend": 450.00},
    {"name": "Carla", "tier": "bronze", "ytd_spend": 120.00},
]

sample_purchase = 300.00
for person in customers:
    person_tier = person.get("tier", "bronze")
    rate = tier_discounts.get(person_tier, 0.0)
    discount_amount = sample_purchase * rate
    print(
        f"{person['name']} ({person_tier}): ${discount_amount:.2f} discount on "
        f"${sample_purchase:.2f}"
    )

# Exercise 7: Nested catalog
print("\n--- Exercise 7: Nested catalog ---")
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}

for product_name, details in catalog.items():
    if details["stock"] < 20:
        print(
            f"LOW STOCK: {product_name} has only {details['stock']} units left "
            f"(${details['price']:.2f} each)"
        )

# Exercise 8: Sales by region
print("\n--- Exercise 8: Sales by region ---")
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]

sales_by_region = {}
for tx in transactions:
    region = tx["region"]
    amount = tx["amount"]
    sales_by_region[region] = sales_by_region.get(region, 0) + amount

for region in sorted(sales_by_region):
    print(f"{region}: {sales_by_region[region]}")