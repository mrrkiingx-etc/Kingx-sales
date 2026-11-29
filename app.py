from flask import Flask, request, redirect 
import json, os 
from datetime import datetime 
 
app = Flask(__name__) 
FILE = "sales.json" 
 
def load_sales(): 
    if os.path.exists(FILE): 
        with open(FILE, "r") as f: 
            return json.load(f) 
    return [] 
 
def save_sales(sales): 
    with open(FILE, "w") as f: 
        json.dump(sales, f) 
 
@app.route('/') 
def home(): 
    sales = load_sales() 
    q = request.args.get("q", "").lower() 
     
    # Filter if person search 
    if q: 
        filtered = [s for s in sales if q in s['name'].lower()] 
    else: 
        filtered = sales 
 
    total = sum(s['price'] for s in filtered) 
    total_all = sum(s['price'] for s in sales) 
    today = datetime.now().strftime("%d %b %Y") 
    today_total = sum(s['price'] for s in sales if s.get('date','').startswith(today[:6]) or s.get('date','') 
== today) 
     
    sales_list = "" 
    for i, s in enumerate(filtered): 
        # find real index for delete 
        real_index = sales.index(s) 
        sales_list += f"<div class='item'><span><b>{s['name']}</b> - ₦{s['price']}<br><small>{s.get('date','')}</small></span> <a href='/delete/{real_index}'>❌</a></div>" 
     
    if not sales_list: 
        sales_list = "<p>No sales found.</p>" 
 
    return f""" 
    <style> 
        body {{ font-family: Arial; background: #f0f2f5; display: flex; justify-content: center; }} 
        .box {{ background: white; padding: 25px; margin-top: 30px; border-radius: 15px; width: 
420px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }} 
        h1 {{ color: #1a73e8; text-align: center; margin: 0; }} 
        .date {{ text-align: center; color: #666; }} 
        h2 {{ background: #e8f0fe; padding: 15px; border-radius: 10px; text-align: center; }} 
        input {{ width: 100%; padding: 10px; margin: 5px 0; border-radius: 8px; border: 1px solid 
#ccc; box-sizing: border-box; }} 
        button {{ width: 100%; padding: 12px; background: #1a73e8; color: white; border: none; 
border-radius: 8px; font-size: 16px; cursor: pointer; }} 
        .item {{ display: flex; justify-content: space-between; padding: 10px; border-bottom: 1px 
solid #eee; }} 
        .item a {{ text-decoration: none; }} 
        .item small {{ color: #888; }} 
    </style> 
    <div class='box'> 
        <h1>Kingx Sales Tracker</h1> 
        <p class='date'>Today: {today}</p> 
        <h2>Total Sales: ₦{total_all}</h2> 
        <form action="/" method="get"> 
            <input type="text" name="q" placeholder="Search e.g Grape..." 
value="{request.args.get('q','')}"> 
            <button type="submit" style="background:#34a853;">Search</button> 
        </form> 
        <p><a href="/">Show All</a> - Showing {len(filtered)} sales</p> 
        <h3>All Sales:</h3> 
        {sales_list} 
        <hr> 
        <h3>Add New Sale:</h3> 
        <form action="/add" method="post"> 
            <input type="text" name="name" placeholder="Product Name e.g Garri" required> 
            <input type="number" name="price" placeholder="Price e.g 1500" required> 
            <button type="submit">Add Sale +</button> 
        </form> 
    </div> 
    """ 
 
@app.route('/add', methods=['POST']) 
def add(): 
    sales = load_sales() 
    today = datetime.now().strftime("%d %b %Y, %I:%M %p") 
    sales.append({'name': request.form['name'], 'price': int(request.form['price']), 'date': today}) 
    save_sales(sales) 
    return redirect('/')
 
@app.route('/delete/<int:index>') 
def delete(index): 
    sales = load_sales() 
    if 0 <= index < len(sales): 
        sales.pop(index) 
        save_sales(sales) 
    return redirect('/')
 
import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)