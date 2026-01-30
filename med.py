import medical_data_v
from unittest import main

# Test your function by calling it here
print("Generating Categorical Plot...")
medical_data_v.draw_cat_plot()

print("Generating Heat Map...")
medical_data_v.draw_heat_map()

print("Plots generated successfully!")

# Run unit tests automatically
print("\nRunning unit tests...")
main(module='test_module', exit=False)
