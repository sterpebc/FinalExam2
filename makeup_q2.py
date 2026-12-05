# Question 2

# Sample data to test with:

sample_vendors = {'Apex Supply': 'Packaging', 'BrightCo': 'Electronics', 'Crown Paper': 'Packaging',
                  'Dunmore': 'Furniture', 'Elm Electric': 'Electronics', 'Fulton Box': 'Packaging'}


# Write your function below this line









# Test calls -- do not change these
# Note that the order of the items in your returned dictionary, and the order of the names in each list, do not matter.
print(vendors_by_category(sample_vendors, 2))   # should print {'Electronics': ['BrightCo', 'Elm Electric'], 'Furniture': ['Dunmore']}
print(vendors_by_category(sample_vendors, 1))   # should print {'Furniture': ['Dunmore']}
