# Question 5

# The sample file orders.csv is in the same folder as this file.

# Sample data to test with:

sample_prices = {'Widget': 12, 'Gadget': 25, 'Gizmo': 8.5}
sample_limits = {'Acme': 500, 'Bolt': 300, 'Cove': 400, 'Dune': 250, 'Echo': 100}


# Write your function below this line









# Test call -- do not change this
# Note that the order of the tuples in your returned list does not matter.
print(over_limit_customers('FinalExam2/orders.csv', sample_prices, sample_limits))   # should print [('Acme', 508.0), ('Bolt', 320.0), ('Dune', 253.0)]
