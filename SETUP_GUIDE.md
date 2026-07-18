# 🚀 Flask Stock Management System - Setup & Run Guide

## **Prerequisites**
Make sure you have Python 3.7+ installed on your system.

## **Step 1: Install Required Packages**

```bash
pip install flask openpyxl
```

Or if you prefer:
```bash
pip install -r requirements.txt
```

## **Step 2: Create requirements.txt** (Optional)

```
Flask==2.3.0
openpyxl==3.10.0
Werkzeug==2.3.0
```

## **Step 3: Run the Flask Application**

Navigate to your project directory and run:

```bash
python flask_app.py
```

Or on Windows:
```powershell
python flask_app.py
```

## **Step 4: Access the Application**

Open your web browser and go to:
```
http://localhost:5000
```

Or
```
http://127.0.0.1:5000
```

## **🎯 Dashboard Features**

### **Available Pages:**
- **Dashboard** - View system statistics and quick actions
- **Stock Management** - Add, view, search, and manage stock items
- **Low Stock Alerts** - See items that need restocking
- **Employees** - View and manage employees
- **Suppliers** - View supplier information

### **Menu Navigation:**
1. **📊 Dashboard** - Main dashboard with metrics
2. **📦 Stock** - Drop-down menu for stock operations
3. **👥 Employees** - Employee management
4. **🏢 Suppliers** - Supplier information

## **📁 Project Structure**

```
stockmanagementsystem/
├── flask_app.py                 # Main Flask application
├── templates/
│   ├── base.html                # Base template (navbar, layout)
│   ├── dashboard.html           # Dashboard page
│   ├── stock_list.html          # All stock items
│   ├── add_stock.html           # Add stock form
│   ├── search_stock.html        # Search stock
│   ├── low_stock.html           # Low stock items
│   ├── employee_list.html       # All employees
│   ├── add_employee.html        # Add employee form
│   └── supplier_list.html       # All suppliers
├── stock_master.xlsx            # Stock data (auto-created)
├── employee_master.xlsx         # Employee data (auto-created)
└── supplier_master.xlsx         # Supplier data (auto-created)
```

## **💡 Tips**

1. **First Run**: The Excel files will be created automatically on first run
2. **Debug Mode**: Edit `flask_app.py` and change `debug=False` for production
3. **Port Change**: To use a different port, modify: `app.run(port=8000)`
4. **Stop Server**: Press `Ctrl + C` in the terminal

## **✨ Features**

✅ Dashboard with real-time statistics  
✅ Stock management (Add, View, Search, Low Stock)  
✅ Employee management  
✅ Supplier management  
✅ Beautiful Bootstrap UI  
✅ Excel data storage  
✅ Responsive design  

## **🔧 Troubleshooting**

### **Port 5000 already in use**
```bash
python flask_app.py --port 8000
```

Or modify the port in `flask_app.py`:
```python
if __name__ == '__main__':
    app.run(port=8000)  # Change port number
```

### **Template not found error**
Make sure your `templates/` folder exists in the same directory as `flask_app.py`

### **Excel file permission error**
Close any Excel files that are open, or restart the Flask server

## **🎉 You're all set!**

Your Flask Stock Management System is now ready to use!
