#!/usr/bin/env python3
# ========================================
# STOCK MANAGEMENT SYSTEM - MAIN APP
# ========================================

import os
import sys

# Add templates to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from templates.stock_template import StockManager
from templates.employee_template import EmployeeManager
from templates.supplier_template import SupplierManager
from templates.dashboard_template import Dashboard

# Initialize managers
stock_manager = StockManager()
employee_manager = EmployeeManager()
supplier_manager = SupplierManager()
dashboard = Dashboard()

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"{title:^70}")
    print("="*70)

# ==================== STOCK MENU ====================

def stock_menu():
    """Stock management menu"""
    while True:
        clear_screen()
        print_header("📦 STOCK MANAGEMENT")
        print("\n1. Add Stock Item")
        print("2. Search Stock Item")
        print("3. View All Stock")
        print("4. Delete Stock Item")
        print("5. View Low Stock Items")
        print("6. Back to Main Menu")
        print("="*70)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            clear_screen()
            print_header("ADD STOCK ITEM")
            try:
                item_code = input("Enter item code: ").strip()
                item_name = input("Enter item name: ").strip()
                category = input("Enter category: ").strip()
                quantity = int(input("Enter quantity: "))
                unit = input("Enter unit: ").strip()
                reorder_level = int(input("Enter reorder level: "))
                min_stock = int(input("Enter minimum stock level: "))
                max_stock = int(input("Enter maximum stock level: "))
                notes = input("Enter notes (optional): ").strip()
                
                if stock_manager.add_stock(item_code, item_name, category, quantity, 
                                          unit, reorder_level, min_stock, max_stock, notes):
                    print("\n✓ Stock item added successfully!")
                else:
                    print("\n❌ Failed to add stock item")
            except ValueError:
                print("\n❌ Invalid input. Please enter valid numbers.")
            input("\nPress Enter to continue...")
        
        elif choice == "2":
            clear_screen()
            print_header("SEARCH STOCK ITEM")
            item_code = input("Enter item code to search: ").strip()
            item = stock_manager.search_stock(item_code)
            
            if item:
                print("\n✓ Item found:")
                print(f"  Code:         {item['code']}")
                print(f"  Name:         {item['name']}")
                print(f"  Category:     {item['category']}")
                print(f"  Quantity:     {item['quantity']}")
                print(f"  Unit:         {item['unit']}")
                print(f"  Reorder Lvl:  {item['reorder_level']}")
                print(f"  Min Stock:    {item['min_stock']}")
                print(f"  Max Stock:    {item['max_stock']}")
                print(f"  Notes:        {item['notes']}")
            else:
                print("\n❌ Item code not found")
            input("\nPress Enter to continue...")
        
        elif choice == "3":
            clear_screen()
            print_header("ALL STOCK ITEMS")
            items = stock_manager.get_all_stock()
            if items:
                print(f"\n{'Code':<10} {'Name':<20} {'Category':<15} {'Qty':<8} {'Unit':<8}")
                print("-"*70)
                for item in items:
                    print(f"{str(item['code']):<10} {str(item['name']):<20} {str(item['category']):<15} "
                          f"{str(item['quantity']):<8} {str(item['unit']):<8}")
            else:
                print("\n❌ No stock items found")
            input("\nPress Enter to continue...")
        
        elif choice == "4":
            clear_screen()
            print_header("DELETE STOCK ITEM")
            item_code = input("Enter item code to delete: ").strip()
            confirm = input("Are you sure? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                if stock_manager.delete_stock(item_code):
                    print("\n✓ Stock item deleted successfully!")
                else:
                    print("\n❌ Item code not found")
            else:
                print("\n⚠️ Deletion cancelled")
            input("\nPress Enter to continue...")
        
        elif choice == "5":
            clear_screen()
            print_header("LOW STOCK ITEMS")
            low_items = stock_manager.get_low_stock()
            if low_items:
                print(f"\n{'Code':<10} {'Name':<20} {'Qty':<8} {'Re-order':<10}")
                print("-"*70)
                for item in low_items:
                    print(f"{item['code']:<10} {item['name']:<20} {item['quantity']:<8} {item['reorder_level']:<10}")
            else:
                print("\n✓ All items are in good stock levels")
            input("\nPress Enter to continue...")
        
        elif choice == "6":
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press Enter to continue...")

# ==================== EMPLOYEE MENU ====================

def employee_menu():
    """Employee management menu"""
    while True:
        clear_screen()
        print_header("👥 EMPLOYEE MANAGEMENT")
        print("\n1. Add Employee")
        print("2. Search Employee")
        print("3. View All Employees")
        print("4. Delete Employee")
        print("5. Update Employee")
        print("6. View by Department")
        print("7. Back to Main Menu")
        print("="*70)
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == "1":
            clear_screen()
            print_header("ADD EMPLOYEE")
            try:
                emp_id = input("Enter employee ID: ").strip()
                name = input("Enter name: ").strip()
                department = input("Enter department: ").strip()
                position = input("Enter position: ").strip()
                salary = input("Enter salary: ").strip()
                contact = input("Enter contact number: ").strip()
                email = input("Enter email: ").strip()
                
                if employee_manager.add_employee(emp_id, name, department, position, salary, contact, email):
                    print("\n✓ Employee added successfully!")
                else:
                    print("\n❌ Failed to add employee")
            except Exception as e:
                print(f"\n❌ Error: {e}")
            input("\nPress Enter to continue...")
        
        elif choice == "2":
            clear_screen()
            print_header("SEARCH EMPLOYEE")
            emp_id = input("Enter employee ID to search: ").strip()
            emp = employee_manager.search_employee(emp_id)
            
            if emp:
                print("\n✓ Employee found:")
                print(f"  ID:           {emp['id']}")
                print(f"  Name:         {emp['name']}")
                print(f"  Department:   {emp['department']}")
                print(f"  Position:     {emp['position']}")
                print(f"  Salary:       {emp['salary']}")
                print(f"  Contact:      {emp['contact']}")
                print(f"  Email:        {emp['email']}")
            else:
                print("\n❌ Employee ID not found")
            input("\nPress Enter to continue...")
        
        elif choice == "3":
            clear_screen()
            print_header("ALL EMPLOYEES")
            employees = employee_manager.get_all_employees()
            if employees:
                print(f"\n{'ID':<10} {'Name':<20} {'Department':<15} {'Position':<15}")
                print("-"*70)
                for emp in employees:
                    print(f"{str(emp['id']):<10} {str(emp['name']):<20} {str(emp['department']):<15} "
                          f"{str(emp['position']):<15}")
            else:
                print("\n❌ No employees found")
            input("\nPress Enter to continue...")
        
        elif choice == "4":
            clear_screen()
            print_header("DELETE EMPLOYEE")
            emp_id = input("Enter employee ID to delete: ").strip()
            confirm = input("Are you sure? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                if employee_manager.delete_employee(emp_id):
                    print("\n✓ Employee deleted successfully!")
                else:
                    print("\n❌ Employee ID not found")
            else:
                print("\n⚠️ Deletion cancelled")
            input("\nPress Enter to continue...")
        
        elif choice == "5":
            clear_screen()
            print_header("UPDATE EMPLOYEE")
            emp_id = input("Enter employee ID: ").strip()
            emp = employee_manager.search_employee(emp_id)
            
            if emp:
                print(f"\nCurrent Info: {emp['name']} | {emp['department']} | {emp['position']}")
                print("\nLeave blank to skip field\n")
                
                name = input("New name: ").strip() or emp['name']
                department = input("New department: ").strip() or emp['department']
                position = input("New position: ").strip() or emp['position']
                salary = input("New salary: ").strip() or emp['salary']
                contact = input("New contact: ").strip() or emp['contact']
                email = input("New email: ").strip() or emp['email']
                
                if employee_manager.update_employee(emp_id, name=name, department=department, 
                                                   position=position, salary=salary, 
                                                   contact=contact, email=email):
                    print("\n✓ Employee updated successfully!")
                else:
                    print("\n❌ Failed to update employee")
            else:
                print("\n❌ Employee ID not found")
            input("\nPress Enter to continue...")
        
        elif choice == "6":
            clear_screen()
            print_header("EMPLOYEES BY DEPARTMENT")
            department = input("Enter department: ").strip()
            employees = employee_manager.get_by_department(department)
            
            if employees:
                print(f"\n{'ID':<10} {'Name':<20} {'Position':<15}")
                print("-"*70)
                for emp in employees:
                    print(f"{str(emp['id']):<10} {str(emp['name']):<20} {str(emp['position']):<15}")
            else:
                print(f"\n❌ No employees found in {department} department")
            input("\nPress Enter to continue...")
        
        elif choice == "7":
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press Enter to continue...")

# ==================== SUPPLIER MENU ====================

def supplier_menu():
    """Supplier management menu"""
    while True:
        clear_screen()
        print_header("🏢 SUPPLIER MANAGEMENT")
        print("\n1. Add Supplier")
        print("2. Search Supplier")
        print("3. View All Suppliers")
        print("4. Delete Supplier")
        print("5. View by Country")
        print("6. Back to Main Menu")
        print("="*70)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            clear_screen()
            print_header("ADD SUPPLIER")
            try:
                supplier_id = input("Enter supplier ID: ").strip()
                name = input("Enter supplier name: ").strip()
                contact_person = input("Enter contact person: ").strip()
                contact_number = input("Enter contact number: ").strip()
                email = input("Enter email: ").strip()
                address = input("Enter address: ").strip()
                city = input("Enter city: ").strip()
                country = input("Enter country: ").strip()
                
                if supplier_manager.add_supplier(supplier_id, name, contact_person, contact_number, 
                                                email, address, city, country):
                    print("\n✓ Supplier added successfully!")
                else:
                    print("\n❌ Failed to add supplier")
            except Exception as e:
                print(f"\n❌ Error: {e}")
            input("\nPress Enter to continue...")
        
        elif choice == "2":
            clear_screen()
            print_header("SEARCH SUPPLIER")
            supplier_id = input("Enter supplier ID to search: ").strip()
            supplier = supplier_manager.search_supplier(supplier_id)
            
            if supplier:
                print("\n✓ Supplier found:")
                print(f"  ID:              {supplier['id']}")
                print(f"  Name:            {supplier['name']}")
                print(f"  Contact Person:  {supplier['contact_person']}")
                print(f"  Contact Number:  {supplier['contact_number']}")
                print(f"  Email:           {supplier['email']}")
                print(f"  Address:         {supplier['address']}")
                print(f"  City:            {supplier['city']}")
                print(f"  Country:         {supplier['country']}")
            else:
                print("\n❌ Supplier ID not found")
            input("\nPress Enter to continue...")
        
        elif choice == "3":
            clear_screen()
            print_header("ALL SUPPLIERS")
            suppliers = supplier_manager.get_all_suppliers()
            if suppliers:
                print(f"\n{'ID':<10} {'Name':<20} {'Contact':<15} {'City':<15}")
                print("-"*70)
                for sup in suppliers:
                    print(f"{str(sup['id']):<10} {str(sup['name']):<20} {str(sup['contact_number']):<15} "
                          f"{str(sup['city']):<15}")
            else:
                print("\n❌ No suppliers found")
            input("\nPress Enter to continue...")
        
        elif choice == "4":
            clear_screen()
            print_header("DELETE SUPPLIER")
            supplier_id = input("Enter supplier ID to delete: ").strip()
            confirm = input("Are you sure? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                if supplier_manager.delete_supplier(supplier_id):
                    print("\n✓ Supplier deleted successfully!")
                else:
                    print("\n❌ Supplier ID not found")
            else:
                print("\n⚠️ Deletion cancelled")
            input("\nPress Enter to continue...")
        
        elif choice == "5":
            clear_screen()
            print_header("SUPPLIERS BY COUNTRY")
            country = input("Enter country: ").strip()
            suppliers = supplier_manager.get_by_country(country)
            
            if suppliers:
                print(f"\n{'ID':<10} {'Name':<20} {'City':<15}")
                print("-"*70)
                for sup in suppliers:
                    print(f"{str(sup['id']):<10} {str(sup['name']):<20} {str(sup['city']):<15}")
            else:
                print(f"\n❌ No suppliers found in {country}")
            input("\nPress Enter to continue...")
        
        elif choice == "6":
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press Enter to continue...")

# ==================== MAIN MENU ====================

def main_menu():
    """Main application menu"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print(" "*10 + "📊 STOCK MANAGEMENT SYSTEM - MAIN MENU")
        print("="*70)
        print("\n1. 📦 Stock Management")
        print("2. 👥 Employee Management")
        print("3. 🏢 Supplier Management")
        print("4. 📈 Dashboard & Reports")
        print("5. Exit")
        print("\n" + "="*70)
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            stock_menu()
        elif choice == "2":
            employee_menu()
        elif choice == "3":
            supplier_menu()
        elif choice == "4":
            os.system(f"{sys.executable} dashboard.py")
        elif choice == "5":
            clear_screen()
            print("\n✓ Thank you for using Stock Management System!")
            print("Goodbye!\n")
            break
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    try:
        print("Stock Management System started...")
        main_menu()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
