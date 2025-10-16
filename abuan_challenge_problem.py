# 1. Create variables
weight = 25  # Example weight in pounds
destination = "international"  # "domestic" or "international"
membership = "premium"  # "standard" or "premium"

# 2. Calculate initial shipping cost
base_cost = 10
shipping_cost = base_cost

# 3. Add surcharge for weight
if weight > 20:
    shipping_cost += 5

# 4. Check if the destination is international
if destination == "international":
    # 5. Check for premium membership to waive international surcharge
    if membership == "premium":
        # Apply premium discount
        shipping_cost *= 0.80  # 20% discount
    else:
        # Double the cost for international shipping
        shipping_cost *= 2

# 6. If standard membership, apply discount before doubling the shipping cost
elif membership == "premium":
     shipping_cost *= 0.80

# 7. Print the detailed breakdown
print("Shipping Cost Breakdown:")
print("Base Cost: $", base_cost)

if weight > 20:
    print("Weight Surcharge: $5")
if destination == "international" and membership != "premium":
    print("International Surcharge: Double the cost")

print("Total Shipping Cost: $", shipping_cost)
