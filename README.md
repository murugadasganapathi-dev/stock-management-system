# 📊 Stock Management System - Flask Web Application

A complete **Stock Management System** with web dashboard built with Flask and Bootstrap. Manage stock items, employees, and suppliers with an easy-to-use web interface.

## 🚀 Quick Start

### **Option 1: Windows Users (Easiest)**
1. Double-click `run_flask.bat` 
2. The application will automatically start
3. Open browser to `http://localhost:5000`

### **Option 2: PowerShell**
```powershell
.\run_flask.ps1
```

### **Option 3: Terminal/Command Prompt**
```bash
python flask_app.py
```

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## 🔧 Manual Setup

### **Step 1: Install Dependencies**
```bash
pip install -r requirements.txt
```

Or individually:
```bash
pip install Flask openpyxl
```

### **Step 2: Run the Application**
```bash
cd e:\muthu\viji\stockmanagementsystem
python flask_app.py
```

### **Step 3: Open in Browser**
Navigate to: `http://localhost:5000`

## 📁 Project Structure

```
stockmanagementsystem/
├── flask_app.py                 ✅ Main Flask application
├── run_flask.bat                ✅ Windows batch runner
├── run_flask.ps1                ✅ PowerShell runner
├── requirements.txt             ✅ Python dependencies
├── SETUP_GUIDE.md               ✅ Detailed setup guide
├── templates/                   ✅ HTML templates
│   ├── base.html               - Base layout with navbar
│   ├── dashboard.html          - Dashboard/home page
│   ├── stock_list.html         - View all stock items
│   ├── add_stock.html          - Add stock form
│   ├── search_stock.html       - Search stock items
│   ├── low_stock.html          - Low stock alerts
│   ├── employee_list.html      - View all employees
│   ├── add_employee.html       - Add employee form
│   └── supplier_list.html      - View all suppliers
├── stock_master.xlsx           📊 Stock data (auto-created)
├── employee_master.xlsx        👥 Employee data (auto-created)
└── supplier_master.xlsx        🏢 Supplier data (auto-created)
```

## ✨ Features

### **📊 Dashboard**
- Real-time statistics
- Total items, quantity, employees, suppliers
- Stock by category breakdown
- Low stock alerts
- Quick action buttons

### **📦 Stock Management**
- ➕ Add new stock items
- 🔍 Search by item code
- 📋 View all stock items
- ⚠️ View low stock items
- Status indicators

### **👥 Employee Management**
- ➕ Add new employees
- 📋 View all employees
- Manage departments and positions

### **🏢 Supplier Management**
- 📋 View all suppliers
- Contact information
- Location details

## 🌐 Navigation

**Top Navigation Bar:**
- 📊 Dashboard - Main dashboard
- 📦 Stock (dropdown)
  - View Stock
  - Add Stock
  - Search Stock
  - Low Stock
- 👥 Employees - Employee management
- 🏢 Suppliers - Supplier information

## 📱 Responsive Design

- ✅ Works on Desktop
- ✅ Works on Tablet
- ✅ Works on Mobile
- Bootstrap 5 responsive grid system

## 🗂️ Data Storage

All data is stored in Excel files in the project directory:
- `stock_master.xlsx` - Stock items
- `employee_master.xlsx` - Employees
- `supplier_master.xlsx` - Suppliers

Files are automatically created on first run.

## ⚙️ Configuration

### Change Port Number

Edit `flask_app.py` and change:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000 to your port
```

### Disable Debug Mode (for Production)

Change `debug=True` to `debug=False` in `flask_app.py`

### Change Secret Key

Update the secret key in `flask_app.py`:
```python
app.secret_key = 'your-new-secret-key-here'
```

## 🐛 Troubleshooting

### **Port Already in Use**
If port 5000 is already in use:
1. Edit `flask_app.py`
2. Change port number: `port=8000` (or any available port)
3. Or kill the process using the port

### **"No module named 'flask'"**
Install Flask:
```bash
pip install Flask
```

### **"No module named 'openpyxl'"**
Install openpyxl:
```bash
pip install openpyxl
```

### **Excel File Permission Error**
- Close any open Excel files
- Restart the Flask application
- Check file permissions

### **Templates Not Found**
Ensure `templates/` folder exists in the same directory as `flask_app.py`

## 📊 Sample Data

To test the application:
1. Add a stock item: Code "A001", Name "Test Item", Category "Chemical"
2. Add an employee: ID "E001", Name "John Doe"
3. View items in dashboard

## 🔐 Security Notes

- Default secret key is for development only
- Change `secret_key` in production
- Set `debug=False` for production deployment
- Validate all user inputs

## 📞 Support

For issues:
1. Check the SETUP_GUIDE.md
2. Review flask_app.py for configuration
3. Ensure all templates are in the templates/ folder

## 📄 File Descriptions

| File | Purpose |
|------|---------|
| `flask_app.py` | Main Flask application with all routes |
| `run_flask.bat` | Windows batch script to run the app |
| `run_flask.ps1` | PowerShell script to run the app |
| `requirements.txt` | Python package dependencies |
| `templates/base.html` | Base template with navbar |
| `templates/dashboard.html` | Dashboard home page |
| `templates/stock_list.html` | Stock items display |
| `templates/add_stock.html` | Add stock form |

## 🎉 You're Ready!

Your Stock Management System is now ready to use. 

**Next Steps:**
1. Run `run_flask.bat` (Windows) or `python flask_app.py`
2. Open `http://localhost:5000` in browser
3. Start adding stock items, employees, and suppliers!

---

**Happy Stock Management!** 📊✨
