#!/usr/bin/env python3
# ========================================
# FLASK APPLICATION - STOCK MANAGEMENT
# ========================================

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import openpyxl
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Excel file names
STOCK_FILE = 'stock_master.xlsx'
EMPLOYEE_FILE = 'employee_master.xlsx'
SUPPLIER_FILE = 'supplier_master.xlsx'

# ==================== HELPER FUNCTIONS ====================

def load_workbook(filename):
    """Load workbook or create if doesn't exist"""
    try:
        if not os.path.exists(filename):
            return None
        return openpyxl.load_workbook(filename)
    except Exception as e:
        print(f"Error loading {filename}: {e}")
        return None

def get_stock_sheet():
    """Get stock sheet"""
    wb = load_workbook(STOCK_FILE)
    if wb:
        return wb["Stock items"] if "Stock items" in wb.sheetnames else None
    return None

def get_employee_sheet():
    """Get employee sheet"""
    wb = load_workbook(EMPLOYEE_FILE)
    if wb:
        return wb["Employees"] if "Employees" in wb.sheetnames else None
    return None

def get_supplier_sheet():
    """Get supplier sheet"""
    wb = load_workbook(SUPPLIER_FILE)
    if wb:
        return wb["suppliers"] if "suppliers" in wb.sheetnames else None
    return None

# ==================== DASHBOARD ROUTES ====================

@app.route('/')
def index():
    """Home page - Dashboard"""
    try:
        # Stock statistics
        stock_sheet = get_stock_sheet()
        total_items = 0
        total_quantity = 0
        low_stock_items = 0
        categories = {}
        
        if stock_sheet:
            for row in range(2, stock_sheet.max_row + 1):
                total_items += 1
                
                quantity = stock_sheet.cell(row, 4).value or 0
                reorder_level = stock_sheet.cell(row, 6).value or 0
                category = stock_sheet.cell(row, 3).value or "Unknown"
                
                total_quantity += quantity
                
                if quantity <= reorder_level:
                    low_stock_items += 1
                
                categories[category] = categories.get(category, 0) + 1
        
        # Employee count
        employee_sheet = get_employee_sheet()
        total_employees = 0
        if employee_sheet:
            total_employees = employee_sheet.max_row - 1
        
        # Supplier count
        supplier_sheet = get_supplier_sheet()
        total_suppliers = 0
        if supplier_sheet:
            total_suppliers = supplier_sheet.max_row - 1
        
        return render_template('dashboard.html',
                             total_items=total_items,
                             total_quantity=total_quantity,
                             low_stock_items=low_stock_items,
                             total_employees=total_employees,
                             total_suppliers=total_suppliers,
                             categories=categories)
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return render_template('dashboard.html')

# ==================== STOCK ROUTES ====================

@app.route('/stock')
def stock_list():
    """View all stock items"""
    try:
        stock_sheet = get_stock_sheet()
        items = []
        
        if stock_sheet:
            for row in range(2, stock_sheet.max_row + 1):
                items.append({
                    'code': stock_sheet.cell(row, 1).value,
                    'name': stock_sheet.cell(row, 2).value,
                    'category': stock_sheet.cell(row, 3).value,
                    'quantity': stock_sheet.cell(row, 4).value,
                    'unit': stock_sheet.cell(row, 5).value,
                    'reorder_level': stock_sheet.cell(row, 6).value,
                })
        
        return render_template('stock_list.html', items=items)
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return render_template('stock_list.html', items=[])

@app.route('/stock/add', methods=['GET', 'POST'])
def add_stock():
    """Add new stock item"""
    if request.method == 'POST':
        try:
            stock_sheet = get_stock_sheet()
            if stock_sheet:
                wb = load_workbook(STOCK_FILE)
                sheet = wb["Stock items"]
                
                row = sheet.max_row + 1
                sheet.cell(row, 1).value = request.form['item_code']
                sheet.cell(row, 2).value = request.form['item_name']
                sheet.cell(row, 3).value = request.form['category']
                sheet.cell(row, 4).value = int(request.form['quantity'])
                sheet.cell(row, 5).value = request.form['unit']
                sheet.cell(row, 6).value = int(request.form['reorder_level'])
                sheet.cell(row, 7).value = int(request.form['min_stock'])
                sheet.cell(row, 8).value = int(request.form['max_stock'])
                sheet.cell(row, 9).value = request.form.get('notes', '')
                
                wb.save(STOCK_FILE)
                flash('Stock item added successfully!', 'success')
                return redirect(url_for('stock_list'))
        except Exception as e:
            flash(f'Error: {e}', 'danger')
    
    return render_template('add_stock.html')

@app.route('/stock/search', methods=['GET', 'POST'])
def search_stock():
    """Search stock items"""
    items = []
    if request.method == 'POST':
        try:
            search_code = request.form['search_code']
            stock_sheet = get_stock_sheet()
            
            if stock_sheet:
                for row in range(2, stock_sheet.max_row + 1):
                    code = stock_sheet.cell(row, 1).value
                    if code and str(code).lower() == search_code.lower():
                        items.append({
                            'code': stock_sheet.cell(row, 1).value,
                            'name': stock_sheet.cell(row, 2).value,
                            'category': stock_sheet.cell(row, 3).value,
                            'quantity': stock_sheet.cell(row, 4).value,
                            'unit': stock_sheet.cell(row, 5).value,
                            'reorder_level': stock_sheet.cell(row, 6).value,
                            'min_stock': stock_sheet.cell(row, 7).value,
                            'max_stock': stock_sheet.cell(row, 8).value,
                            'notes': stock_sheet.cell(row, 9).value,
                        })
            
            if not items:
                flash('Item not found', 'warning')
        except Exception as e:
            flash(f'Error: {e}', 'danger')
    
    return render_template('search_stock.html', items=items)

@app.route('/stock/low-stock')
def low_stock():
    """View low stock items"""
    try:
        stock_sheet = get_stock_sheet()
        items = []
        
        if stock_sheet:
            for row in range(2, stock_sheet.max_row + 1):
                quantity = stock_sheet.cell(row, 4).value or 0
                reorder_level = stock_sheet.cell(row, 6).value or 0
                
                if quantity <= reorder_level:
                    items.append({
                        'code': stock_sheet.cell(row, 1).value,
                        'name': stock_sheet.cell(row, 2).value,
                        'quantity': quantity,
                        'reorder_level': reorder_level,
                        'status': '🔴 Critical' if quantity <= reorder_level * 0.5 else '🟡 Warning'
                    })
        
        return render_template('low_stock.html', items=items)
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return render_template('low_stock.html', items=[])

# ==================== EMPLOYEE ROUTES ====================

@app.route('/employees')
def employee_list():
    """View all employees"""
    try:
        employee_sheet = get_employee_sheet()
        employees = []
        
        if employee_sheet:
            for row in range(2, employee_sheet.max_row + 1):
                employees.append({
                    'id': employee_sheet.cell(row, 1).value,
                    'name': employee_sheet.cell(row, 2).value,
                    'department': employee_sheet.cell(row, 3).value,
                    'position': employee_sheet.cell(row, 4).value,
                    'salary': employee_sheet.cell(row, 5).value,
                    'contact': employee_sheet.cell(row, 6).value,
                    'email': employee_sheet.cell(row, 7).value,
                })
        
        return render_template('employee_list.html', employees=employees)
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return render_template('employee_list.html', employees=[])

@app.route('/employees/add', methods=['GET', 'POST'])
def add_employee():
    """Add new employee"""
    if request.method == 'POST':
        try:
            employee_sheet = get_employee_sheet()
            if employee_sheet:
                wb = load_workbook(EMPLOYEE_FILE)
                sheet = wb["Employees"]
                
                row = sheet.max_row + 1
                sheet.cell(row, 1).value = request.form['emp_id']
                sheet.cell(row, 2).value = request.form['name']
                sheet.cell(row, 3).value = request.form['department']
                sheet.cell(row, 4).value = request.form['position']
                sheet.cell(row, 5).value = request.form['salary']
                sheet.cell(row, 6).value = request.form['contact']
                sheet.cell(row, 7).value = request.form['email']
                
                wb.save(EMPLOYEE_FILE)
                flash('Employee added successfully!', 'success')
                return redirect(url_for('employee_list'))
        except Exception as e:
            flash(f'Error: {e}', 'danger')
    
    return render_template('add_employee.html')

# ==================== SUPPLIER ROUTES ====================

@app.route('/suppliers')
def supplier_list():
    """View all suppliers"""
    try:
        supplier_sheet = get_supplier_sheet()
        suppliers = []
        
        if supplier_sheet:
            for row in range(2, supplier_sheet.max_row + 1):
                suppliers.append({
                    'id': supplier_sheet.cell(row, 1).value,
                    'name': supplier_sheet.cell(row, 2).value,
                    'contact': supplier_sheet.cell(row, 3).value,
                    'phone': supplier_sheet.cell(row, 4).value,
                    'email': supplier_sheet.cell(row, 5).value,
                    'address': supplier_sheet.cell(row, 6).value,
                })
        
        return render_template('supplier_list.html', suppliers=suppliers)
    except Exception as e:
        flash(f'Error: {e}', 'danger')
        return render_template('supplier_list.html', suppliers=[])

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
