import openpyxl
print("Stock management system started")
import openpyxl
import os
file_name = "stock_master.xlsx"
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
    
    import openpyxl
    file_name = "stock_master.xlsx"

    #open the existing excel file
    workbook = openpyxl.load_workbook(file_name)

    #select stock sheet
    sheet = workbook["Stock"] 

#example new stock entry
item_code = "A001"
item_name = "TASKI R1"
category = "Chemical"
quantity = 10
unit = "litter"
reorder_level = 5
minimum_stock_level = 2
maximum_stock_level = 20
notes = "TASKI."

#find next empty row
row = sheet.max_row + 1

#add data into excel
sheet.cell(row, 1).value = item_code
sheet.cell(row, 2).value = item_name
sheet.cell(row, 3).value = category
sheet.cell(row, 4).value = quantity
sheet.cell(row, 5).value = unit
sheet.cell(row, 6).value = reorder_level
sheet.cell(row, 7).value = minimum_stock_level
sheet.cell(row, 8).value = maximum_stock_level
sheet.cell(row, 9).value = notes

#save the excel file
workbook.save(file_name)

print(f"stock iteam '{item_name}' added successfully.")

#search stock by item code
search_code = ("enter item code to search")

found=False

for row in sheet.iter_rows(min_row=2, values_only=True):
    if row[0] == search_code:
        print("Item found")
        print(f"Item code: {row[0]}")
        print(f"Item name: {row[1]}")
        print(f"Category: {row[2]}")
        print(f"Quantity: {row[3]}")
        print(f"Unit: {row[4]}")
        print(f"Reorder level: {row[5]}")
        print(f"Minimum stock level: {row[6]}")
        print(f"Maximum stock level: {row[7]}")
        print(f"Notes: {row[8]}")
        found=True
        break

if not found:
    print("Item code not found")

    #low stock check
    print("\nlow stock report:")

    for row in sheet.iter_rows(min_row=2, values_only=True):
        item_code = row[0]
        item_name = row[1]
        quantity = row[3]
        reorder_level = row[5]

        if quantity <= reorder_level:
            print(f"re-order required")
            print(f"Item code: {item_code}")
            print(f"Item name: {item_name}")
            print(f"current Quantity: {quantity}")
            print(f"Reorder level: {reorder_level}")
            print("-----------------------------")

#stock issued

issue_code = input("Enter item code to issue: ")
issue_quantity = int(input("Enter quantity to issue: "))

found = False

for now in range(2, sheet.max_row + 1):
    if sheet.cell(now, 1).value == issue_code:
        
        current_quantity = sheet.cell(now, 4).value
        
        if crrent_quantity >= issue_quantity:
            sheet.cell(now, 4).value = current_quantity - issue_quantity
            print(f"Stock issued successfully.")
            print(f"remaining quantity:",current_quantity - issue_quantity)
        else:
            print(f"not enough stock available")

            found = True
            break

        if not found:
            print("Item code not found")

            workbook.save(file_name)

            # stock in (receiving materials)

            receive_code = input("Enter item code to receive: ")
            receive_quantity = int(input("Enter quantity to receive: "))

            found = False

            for now in range(2, sheet.max_row + 1):
                if sheet.cell(now, 1).value == receive_code:
                    current_quantity = sheet.cell(now, 4).value
                    sheet.cell(now, 4).value = current_quantity + receive_quantity
                    print(f"Stock received successfully.")
                    print(f"Updated quantity:", current_quantity + receive_quantity)
                    found = True
                    break

            if not found:
                print("Item code not found")

workbook.save(file_name)

# stock report
print("\nStock report:")

for row in sheet.iter_rows(min_row=2, values_only=True):
    print("__________________________________")
    print(f"Item code: {row[0]}")
    print(f"Item name: {row[1]}")
    print(f"Category: {row[2]}")
    print(f"Quantity: {row[3]},row[4]")
    print(f"reorder level: {row[5]}")
    print(f"minimum stock level: {row[6]}")
    print(f"maximum stock level: {row[7]}")
    print(f"Notes: {row[8]}")

    print("__________________________________")
    print("Stock management system completed")

