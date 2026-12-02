# Vehicle Service Centre Management

# 1. Create a dictionary with vehicle numbers and customer names
vehicles = {
    "TN38AB1234": "Rahul",
    "TN37CD5678": "Priya",
    "TN39EF9012": "Arun",
    "TN40GH3456": "Kumar"
}

# 2. Display all vehicle numbers and customer names using a loop
print("Vehicle Service Records:")
for vehicle_no, customer_name in vehicles.items():
    print("Vehicle Number:", vehicle_no, "| Customer Name:", customer_name)

# 3. Search for a vehicle number entered by the user
search_vehicle = input("\nEnter the vehicle number to search: ")

if search_vehicle in vehicles:
    print("Customer Name:", vehicles[search_vehicle])
else:
    print("Vehicle number not found.")

# 4. Update the customer name associated with a vehicle number
update_vehicle = input("\nEnter the vehicle number to update: ")

if update_vehicle in vehicles:
    new_name = input("Enter the new customer name: ")
    vehicles[update_vehicle] = new_name
    print("Customer name updated successfully.")
else:
    print("Vehicle number not found.")

# 5. Add a new vehicle record
new_vehicle = input("\nEnter a new vehicle number: ")
new_customer = input("Enter the customer name: ")

vehicles[new_vehicle] = new_customer
print("New vehicle record added successfully.")

# 6. Remove a vehicle record when service is completed
remove_vehicle = input("\nEnter the vehicle number whose service is completed: ")

if remove_vehicle in vehicles:
    del vehicles[remove_vehicle]
    print("Vehicle record removed successfully.")
else:
    print("Vehicle number not found.")

# 7. Display final vehicle records and total number of records
print("\nFinal Vehicle Service Records:")

for vehicle_no, customer_name in vehicles.items():
    print("Vehicle Number:", vehicle_no, "| Customer Name:", customer_name)

print("Total number of records:", len(vehicles))