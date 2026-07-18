import openpyxl

from app import add_stock

workbook_path = "stock.xlsx"
try:
    wb = openpyxl.load_workbook(workbook_path)
    sheet = wb.active
except FileNotFoundError:
    wb = openpyxl.Workbook()
    sheet = wb.active
    sheet.append(["Item Code", "Item Name", "Quantity", "Price"])


def delete_stock():
    item_code = input("Enter item code to delete: ")
    found = False
    for row in range(2, sheet.max_row + 1):
        if str(sheet.cell(row, 1).value) == item_code:
            sheet.delete_rows(row)
            print(f"Item with code {item_code} deleted successfully.")
            found = True
            break
    if not found:
        print("Item code not found")


def supplier_master():
    # Use a separate sheet for suppliers
    print("\nSupplier Master:")
    suppliers_sheet_name = "suppliers"
    if suppliers_sheet_name in wb.sheetnames:
        suppliers = wb[suppliers_sheet_name]
    else:
        suppliers = wb.create_sheet(suppliers_sheet_name)
        suppliers.append(["Supplier ID", "Supplier Name", "Contact Number", "Email", "Address"]) 

    supplier_id = input("Enter supplier ID: ")
    supplier_name = input("Enter supplier name: ")
    contact_number = input("Enter contact number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    suppliers.append([supplier_id, supplier_name, contact_number, email, address])
    print(f"Supplier {supplier_name} added successfully.")


def main():
    while True:
        print("7. Delete stock")
        print("8. Supplier master")
        print("9. Exit")
        choice = input("Enter your choice: ")
        if choice == "7":
            delete_stock()
        elif choice == "8":
            supplier_master()
        elif choice == "9":
            print("program closed")
            break
        else:
            print("Invalid choice. Please try again.")
    wb.save(workbook_path)


if __name__ == "__main__":
    main()

def supplier_master():
    supplier_id = input("Enter supplier ID: ")
    supplier_name = input("Enter supplier name: ")
    contact_number = input("Enter contact number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    
    supplier_id.append([supplier_id, supplier_name, contact_number, email, address])
    print(f"Supplier {supplier_name} added successfully.")


def main():
    while True:
        print("\n=== Main Menu ===")
        print("1. Add Stock")
        print("2. View Stock")
        print("3. Delete Stock")
        print("4. Employee Master")
        print("5. Supplier Master")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_stock()
        elif choice == "2":
            view_stock() # type: ignore
        elif choice == "3":
            delete_stock()
        elif choice == "4":
            employee_master() # type: ignore
        elif choice == "5":
            supplier_master()
        elif choice == "6":
            print("Program closed")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

def add_employee_master():
    """Add new employee"""
    print("\n--- Add Employee ---")
    employee_id = input("Enter employee ID: ")
    employee_name = input("Enter employee name: ")
    department = input("Enter department: ")
    position = input("Enter position: ")
    salary = input("Enter salary: ")
    contact_number = input("Enter contact number: ")
    email = input("Enter email: ")

    row = employee_sheet.max_row + 1 # type: ignore
    employee_sheet.cell(row, 1).value = employee_id # type: ignore
    employee_sheet.cell(row, 2).value = employee_name # type: ignore
    employee_sheet.cell(row, 3).value = department # type: ignore
    employee_sheet.cell(row, 4).value = position # type: ignore
    employee_sheet.cell(row, 5).value = salary # type: ignore
    employee_sheet.cell(row, 6).value = contact_number # type: ignore
    employee_sheet.cell(row, 7).value = email # type: ignore

    employee_workbook.save(employee_file) # type: ignore
    print(f"Employee '{employee_name}' added successfully.")


def view_employees():
    """View all employees"""
    print("\n--- View All Employees ---")
    print("__________________________________")
    
    for row in range(2, employee_sheet.max_row + 1): # type: ignore
        print(f"Employee ID: {employee_sheet.cell(row, 1).value}") # type: ignore
        print(f"Name: {employee_sheet.cell(row, 2).value}") # type: ignore
        print(f"Department: {employee_sheet.cell(row, 3).value}") # type: ignore
        print(f"Position: {employee_sheet.cell(row, 4).value}") # type: ignore
        print(f"Salary: {employee_sheet.cell(row, 5).value}") # type: ignore
        print(f"Contact: {employee_sheet.cell(row, 6).value}") # type: ignore
        print(f"Email: {employee_sheet.cell(row, 7).value}") # type: ignore
        print("__________________________________")


def search_employee():
    """Search employee by ID"""
    print("\n--- Search Employee ---")
    search_id = input("Enter employee ID to search: ")
    found = False

    for row in range(2, employee_sheet.max_row + 1): # pyright: ignore[reportUndefinedVariable] # type: ignore
        if employee_sheet.cell(row, 1).value == search_id: # type: ignore
            print("\nEmployee found:")
            print(f"Employee ID: {employee_sheet.cell(row, 1).value}") # type: ignore
            print(f"Name: {employee_sheet.cell(row, 2).value}") # type: ignore
            print(f"Department: {employee_sheet.cell(row, 3).value}") # type: ignore
            print(f"Position: {employee_sheet.cell(row, 4).value}") # type: ignore # type: ignore
            print(f"Salary: {employee_sheet.cell(row, 5).value}") # type: ignore
            print(f"Contact: {employee_sheet.cell(row, 6).value}") # type: ignore
            print(f"Email: {employee_sheet.cell(row, 7).value}") # type: ignore
            found = True
            break

    if not found:
        print("Employee ID not found")


def delete_employee():
    """Delete employee by ID"""
    print("\n--- Delete Employee ---")
    delete_id = input("Enter employee ID to delete: ")
    found = False

    for row in range(2, employee_sheet.max_row + 1): # type: ignore
        if employee_sheet.cell(row, 1).value == delete_id: # type: ignore
            employee_sheet.delete_rows(row) # type: ignore
            print(f"Employee with ID {delete_id} deleted successfully.")
            found = True
            break

    if not found:
        print("Employee ID not found")

    employee_workbook.save(employee_file) # type: ignore


def employee_master():
    """Employee Master menu"""
    while True:
        print("\n=== Employee Master ===")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Delete Employee")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee() # type: ignore
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice. Please try again.")
