
delivery_routes = [
    "Route A10", "Route B25", "Route C30", "Route D45", "Route E60",
    "Route F70", "Route N01", "Route N02", "Route P15", "Route Q20"
]
print("1. Initial List of Routes:\n", delivery_routes)


delivery_routes.append("Route Z99")
delivery_routes.remove("Route B25")
print("\n2. List After Append and Remove:\n", delivery_routes)


delivery_routes.sort()
print("\n3a. List After Sorting (A-Z):\n", delivery_routes)
delivery_routes.reverse()
print("\n3b. List After Reversing (Z-A):\n", delivery_routes)

n_count = sum(1 for route in delivery_routes if route.startswith("Route N"))
print(f"\n4. Count of Routes Starting with 'Route N': {n_count}")

delivery_routes.append("Route Long-Distance R-12345")
long_routes = [route for route in delivery_routes if len(route) > 10]
print("\n5. New List of Routes Longer Than 10 Characters:\n", long_routes)