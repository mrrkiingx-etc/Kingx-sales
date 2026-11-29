from flask import Flask, request, redirect
import json, os
from datetime import datetime

app = Flask(__name__)
FILE = "sales.json"

def load_sales():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def save_sales(sales):
    with open(FILE, "w") as f:
        json.dump(sales, f)

@app.route("/")
def home():
    sales = load_sales()
    q = request.args.get("q", "").lower()

    if q:
        filtered = [s for s in sales if q in s["name"].lower()]
    else:
        filtered = sales

    total_all = sum(s["price"] for s in sales)
    today = datetime.now().strftime("%d %b %Y")
    today_total = sum(
        s["price"] for s in sales if s.get("date", "").startswith(today)
    )

    sales_list = ""
    for s in filtered:
        real_index = sales.index(s)
        sales_list += f"""
        <div class="item">
            <div class="item-left">
                <div class="avatar">{s["name"][0].upper()}</div>
                <div>
                    <b>{s["name"]}</b>
                    <small>{s.get("date", "")}</small>
                </div>
            </div>
            <div class="item-right">
                <b class="price">₦{s["price"]:,}</b>
                <a class="del" href="/delete/{real_index}">✕</a>
            </div>
        </div>
        """

    if not sales_list:
        sales_list = """
        <div class="empty">
            📦 No sales yet.<br>
            <small>Add your first sale below.</small>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Kingx Sales Tracker - Track Your Business Sales in Nigeria</title>
<meta name="description" content="Kingx Sales Tracker helps Nigerian business owners track daily sales, manage products and grow profit. Free, fast and easy to use.">
<meta name="keywords" content="Kingx Sales Tracker, sales tracker Nigeria, business sales app">
<meta property="og:title" content="Kingx Sales Tracker">
<meta property="og:description" content="Track your daily sales like a real business. Built by Kingx.">
<style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: 'Segoe UI', Arial, sans-serif; background: #0a0f0d; color: #fff; padding: 16px 12px 40px; }}
.topbar {{ max-width: 460px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center; padding: 6px 4px 14px; }}
.logo {{ font-weight: 800; font-size: 19px; }}
.logo span {{ color: #00d26a; }}
.pill {{ background: #1a2a22; color: #00d26a; padding: 6px 12px; border-radius: 20px; font-size: 12px; font-weight: 700; }}
.hero {{ max-width: 460px; margin: 0 auto; background: linear-gradient(135deg, #00d26a, #00a854); border-radius: 20px; padding: 22px 20px; }}
.hero small {{ opacity: .85; font-size: 13px; }}
.hero h1 {{ font-size: 36px; margin: 6px 0 2px; }}
.hero p {{ font-size: 13px; opacity: .9; }}
.stats {{ max-width: 460px; margin: 14px auto; display: flex; gap: 12px; }}
.stat {{ flex: 1; background: #161f1b; border: 1px solid #26332c; border-radius: 16px; padding: 14px; }}
.stat small {{ color: #9aa8a0; font-size: 12px; }}
.stat b {{ display: block; font-size: 18px; margin-top: 4px; }}
.card {{ max-width: 460px; margin: 0 auto; background: #131a17; border: 1px solid #26332c; border-radius: 20px; padding: 18px; }}
.search-row {{ display: flex; gap: 8px; }}
input {{ flex: 1; background: #0f1512; border: 1px solid #2a3a32; color: #fff; padding: 13px 14px; border-radius: 12px; outline: none; font-size: 15px; }}
input::placeholder {{ color: #7a8a82; }}
.btn {{ background: #00d26a; color: #000; font-weight: 800; border: none; padding: 13px 18px; border-radius: 12px; cursor: pointer; font-size: 14px; }}
.btn-full {{ width: 100%; padding: 14px; font-size: 16px; margin-top: 10px; }}
.section-title {{ display: flex; justify-content: space-between; align-items: center; margin: 18px 0 10px; }}
.section-title h3 {{ font-size: 16px; }}
.section-title a {{ color: #00d26a; text-decoration: none; font-size: 13px; }}
.item {{ display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-bottom: 1px solid #222f29; }}
.item-left {{ display: flex; gap: 12px; align-items: center; }}
.avatar {{ width: 42px; height: 42px; border-radius: 12px; background: #1e2e26; color: #00d26a; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 18px; }}
.item-left small {{ display: block; color: #8a9a92; font-size: 12px; margin-top: 2px; }}
.item-right {{ display: flex; gap: 12px; align-items: center; }}
.price {{ color: #00d26a; }}
.del {{ color: #ff5a5a; text-decoration: none; font-size: 14px; background: #2a1a1a; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; border-radius: 50%; }}
.empty {{ text-align: center; padding: 20px; color: #8a9a92; line-height: 1.6; }}
.add-title {{ margin: 20px 0 12px; font-size: 16px; }}
.add-form input {{ width: 100%; margin-bottom: 10px; }}
.footer {{ text-align: center; color: #6a7a72; font-size: 12px; margin-top: 20px; }}
</style>
</head>
<body>
<div class="topbar">
    <div class="logo">KINGX <span>• SALES</span></div>
    <div class="pill">{today}</div>
</div>
<div class="hero">
    <small>Total Balance • All Time</small>
    <h1>₦{total_all:,}</h1>
    <p>{len(sales)} sales recorded • Today: ₦{today_total:,}</p>
</div>
<div class="stats">
    <div class="stat"><small>Today Sales</small><b>₦{today_total:,}</b></div>
    <div class="stat"><small>Total Sales</small><b>{len(sales)}</b></div>
</div>
<div class="card">
    <form action="/" method="get" class="search-row">
        <input type="text" name="q" placeholder="🔍 Search product..." value="{request.args.get("q", "")}">
        <button class="btn" type="submit">Search</button>
    </form>
    <div class="section-title">
        <h3>Recent Sales</h3>
        <a href="/">Show All • {len(filtered)}</a>
    </div>
    {sales_list}
    <div class="add-title">➕ Add New Sale</div>
    <form action="/add" method="post" class="add-form">
        <input type="text" name="name" placeholder="Product Name e.g Beans, Garri" required>
        <input type="number" name="price" placeholder="Price e.g 2000" required>
        <button class="btn btn-full" type="submit">Add Sale +</button>
    </form>
</div>
<p class="footer">© 2026 Kingx Sales Tracker • Built for Nigerian Businesses</p>
</body>
</html>
"""

@app.route("/add", methods=["POST"])
def add():
    sales = load_sales()
    today = datetime.now().strftime("%d %b %Y, %I:%M %p")
    sales.append(
        {
            "name": request.form["name"],
            "price": int(request.form["price"]),
            "date": today,
        }
    )
    save_sales(sales)
    return redirect("/")

@app.route("/delete/<int:index>")
def delete(index):
    sales = load_sales()
    if 0 <= index < len(sales):
        sales.pop(index)
        save_sales(sales)
    return redirect("/")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
