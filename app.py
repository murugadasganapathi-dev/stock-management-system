import openpyxl
import os

print("Stock management system started")

file_name = "stock_master.xlsx"
workbook = None
sheet = None

def load_workbook():
    global workbook, sheet
    try:
        if not os.path.exists(file_name):
            workbook = openpyxl.Workbook()
            sheet = workbook.active
            sheet.title = "Stock items"
            
            sheet['A1'] = "Item code"
            sheet['B1'] = "Item name"
            sheet['C1'] = "Category"
            sheet['D1'] = "Quantity"
            sheet['E1'] = "unit"
            sheet['F1'] = "reorder level"
            sheet['G1'] = "minimum stock level"
            sheet['H1'] = "maximum stock level"
            sheet['I1'] = "notes"
            workbook.save(file_name)
            print(f"Excel file '{file_name}' created successfully.")
        else:
            workbook = openpyxl.load_workbook(file_name)
            sheet = workbook["Stock items"]
    except Exception as e:
        print(f"Error loading workbook: {e}")
        print("Starting with empty data...")

# Load workbook on startup
load_workbook()

def add_stock():
    """Add new stock item"""
    print("\n=== Add Stock ===")
    try:
        item_code = input("Enter item code: ")
        item_name = input("Enter item name: ")
        category = input("Enter category: ")
        quantity = int(input("Enter quantity: "))
        unit = input("Enter unit: ")
        reorder_level = int(input("Enter reorder level: "))
        minimum_stock_level = int(input("Enter minimum stock level: "))
        maximum_stock_level = int(input("Enter maximum stock level: "))
        notes = input("Enter notes: ")

        if sheet:
            row = sheet.max_row + 1
            sheet.cell(row, 1).value = item_code
            sheet.cell(row, 2).value = item_name
            sheet.cell(row, 3).value = category
            sheet.cell(row, 4).value = quantity
            sheet.cell(row, 5).value = unit
            sheet.cell(row, 6).value = reorder_level
            sheet.cell(row, 7).value = minimum_stock_level
            sheet.cell(row, 8).value = maximum_stock_level
            sheet.cell(row, 9).value = notes
            
            workbook.save(file_name)
            print(f"Stock item '{item_name}' added successfully.")
        else:
            print("Error: Workbook not loaded")
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"Error: {e}")

def search_stock():
    """Search stock by item code"""
    print("\n=== Search Stock ===")
    if not sheet:
        print("Error: Workbook not loaded")
        return
    
    search_code = input("Enter item code to search: ")
    found = False

    for row in range(2, sheet.max_row + 1):
        if sheet.cell(row, 1).value == search_code:
            print("\nItem found:")
            print(f"Item Code: {sheet.cell(row, 1).value}")
            print(f"Item Name: {sheet.cell(row, 2).value}")
            print(f"Category: {sheet.cell(row, 3).value}")
            print(f"Quantity: {sheet.cell(row, 4).value}")
            print(f"Unit: {sheet.cell(row, 5).value}")
            print(f"Reorder Level: {sheet.cell(row, 6).value}")
            print(f"Minimum Stock Level: {sheet.cell(row, 7).value}")
            print(f"Maximum Stock Level: {sheet.cell(row, 8).value}")
            print(f"Notes: {sheet.cell(row, 9).value}")
            found = True
            break

    if not found:
        print("Item code not found")

def stock_issue():
    """Issue stock"""
    print("\n=== Stock Issue ===")
    if not sheet:
        print("Error: Workbook not loaded")
        return
        
    try:
        issue_code = input("Enter item code to issue: ")
        issue_quantity = int(input("Enter quantity to issue: "))
        found = False

        for row in range(2, sheet.max_row + 1):
            if sheet.cell(row, 1).value == issue_code:
                current_quantity = sheet.cell(row, 4).value
                
                if current_quantity >= issue_quantity:
                    sheet.cell(row, 4).value = current_quantity - issue_quantity
                    print(f"Stock issued successfully.")
                    print(f"Remaining quantity: {current_quantity - issue_quantity}")
                else:
                    print(f"Not enough stock available. Current: {current_quantity}")
                
                found = True
                break

        if not found:
            print("Item code not found")

        workbook.save(file_name)
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"Error: {e}")

def stock_receive():
    """Receive stock"""
    print("\n=== Stock Receive ===")
    if not sheet:
        print("Error: Workbook not loaded")
        return
        
    try:
        receive_code = input("Enter item code to receive: ")
        receive_quantity = int(input("Enter quantity to receive: "))
        found = False

        for row in range(2, sheet.max_row + 1):
            if sheet.cell(row, 1).value == receive_code:
                current_quantity = sheet.cell(row, 4).value
                sheet.cell(row, 4).value = current_quantity + receive_quantity
                print(f"Stock received successfully.")
                print(f"Updated quantity: {current_quantity + receive_quantity}")
                found = True
                break

        if not found:
            print("Item code not found")

        workbook.save(file_name)
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"Error: {e}")

def stock_report():
    """Display stock report"""
    print("\n=== Stock Report ===")
    if not sheet:
        print("Error: Workbook not loaded")
        return
        
    print("__________________________________")
    
    for row in range(2, sheet.max_row + 1):
        print(f"Item Code: {sheet.cell(row, 1).value}")
        print(f"Item Name: {sheet.cell(row, 2).value}")
        print(f"Category: {sheet.cell(row, 3).value}")
        print(f"Quantity: {sheet.cell(row, 4).value}")
        print(f"Unit: {sheet.cell(row, 5).value}")
        print(f"Reorder Level: {sheet.cell(row, 6).value}")
        print(f"Minimum Stock Level: {sheet.cell(row, 7).value}")
        print(f"Maximum Stock Level: {sheet.cell(row, 8).value}")
        print(f"Notes: {sheet.cell(row, 9).value}")
        print("__________________________________")

def main():
    """Main menu"""
    while True:
        print("\n========== STOCK MANAGEMENT SYSTEM ==========")
        print("1. Add Stock")
        print("2. Search Stock")
        print("3. Stock Issue")
        print("4. Stock Receive")
        print("5. Stock Report")
        print("6. Exit")
        print("===========================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_stock()
        elif choice == "2":
            search_stock()
        elif choice == "3":
            stock_issue()
        elif choice == "4":
            stock_receive()
        elif choice == "5":
            stock_report()
        elif choice == "6":
            print("Program closed. Thank you!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

