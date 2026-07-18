from openpyxl import load_workbook

import app


@app.route('/dashboard')
def dashboard():

    wb = load_workbook('stock.xlsx')
    wb = wb["stock"]

    totel_items = wb.max_row - 1

    totel_quantity = 0
    low_stock_items = 0

    for row in wb.iter_rows(min_row=2, values_only=True):
        quantity = row[3]  # quality column
        reorder = row[6]   # reorder level column

        if quantity:
            totel_quantity += quantity

        if quantity <= reorder:
            low_stock_items += 1

     return render_template( # type: ignore
         "dashboard.html",
          totel_items=totel_items,
          totel_quantity=totel_quantity,
          low_stock_items=low_stock_items
          )          
