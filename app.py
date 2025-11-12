from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# ---------------------------
# Database connection setup
# ---------------------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",         # <-- MY SQL
    "password": "root",  
    "database": "grocerydb"
}

def get_db_cursor():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    return conn, cursor

# ---------------------------
# Home Page (Items display)
# ---------------------------
@app.route('/')
def index():
    conn, cursor = get_db_cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', items=items)

# ---------------------------
# Generate Bill Page
# ---------------------------
@app.route('/bill', methods=['POST'])
def bill():
    conn, cursor = get_db_cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    cursor.close()
    conn.close()

    total = 0.0
    bill_items = []

    for item in items:
        # form field name is the item_id
        qty_str = request.form.get(str(item['item_id']), '0')
        try:
            qty = int(qty_str)
        except ValueError:
            qty = 0
        if qty > 0:
            price = float(item['price'])  # convert Decimal to float
            subtotal = price * qty
            total += subtotal
            bill_items.append({
                'name': item['item_name'],
                'price': price,
                'qty': qty,
                'subtotal': subtotal
            })

    # Greedy discount rules
    if total > 1000:
      discount = 0.15 * total
    elif total > 500:
      discount = 0.10 * total
    elif total > 300:
      discount = 0.05 * total
    else:
      discount = 0


    final_total = total - discount

    return render_template('bill.html',
                       bill_items=bill_items,
                       total=total,
                       discount=discount,
                       final_total=final_total,)


# ---------------------------
# Run Flask App
# ---------------------------
if __name__ == '__main__':
    app.run(debug=True)
