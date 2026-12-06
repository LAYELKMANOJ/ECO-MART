# EcoCart — Sustainable E-Commerce Platform

EcoCart is a full-stack, responsive sustainable e-commerce platform built with **Python Flask**, **MySQL (`ecocart_db`)**, **SQLAlchemy**, **Bootstrap 5**, **Chart.js**, and **ReportLab**.
 
---
 
## Key Features

- **Modern Eco Storefront**: Hero & collection banners, 6 curated sustainability categories, featured/bestselling/new-arrival/special-offer shelves, live search autocomplete, product comparison (up to 4 items), recently viewed items, and dark/light mode toggle.
- **6 Product Categories & 24 Sample Products**:
  1. Eco-Friendly Essentials (water bottles, bamboo toothbrushes, cloth bags, bento lunch boxes)
  2. Sustainable Fashion (organic cotton tees, hemp overshirts, recycled cork sneakers, khadi scarves)
  3. Stationery (recycled notebooks, plantable seed pens, sugarcane paper, kraft folders)
  4. Home & Kitchen (bamboo utensils, borosilicate glass containers, refillable cleaners, beeswax wraps)
  5. Personal Care (natural soaps, organic face serum, shampoo bars, bamboo safety razor)
  6. Gardening (herb seed kits, terracotta/coir pots, ash-wood tools, kitchen composter)
- **Authentication & Account Management**: Secure Werkzeug password hashing, Flask-Login sessions, profile editing, password change, saved delivery addresses, wishlist, and order history.
- **Cart, Coupons, Checkout & Simulated Payments**: DB-backed cart (with seamless guest-cart merge on login), discount coupons (`ECO15`, `GREEN100`, `EARTHDAY20`), Cash on Delivery, simulated UPI, and test Card payments.
- **Order Tracking & PDF Invoices**: 6-stage order tracking timeline (`Order Placed` -> `Confirmed` -> `Processing` -> `Shipped` -> `Out for Delivery` -> `Delivered`, plus `Cancelled`), order cancellation with automatic stock restoration, and downloadable PDF invoices.
- **Eco Impact Tracker (Unique Feature)**: Product Eco Scores (0–100), illustrative plastic-waste-avoided & CO₂e estimates, personal Eco Champion tiers, and Chart.js visualizations.
- **Protected Admin Dashboard**: Role-based access control, sales & category charts, low-stock alerts, products & multi-image upload CRUD, categories, orders status updates, customers, reviews moderation, coupons, homepage banners, contact inbox, and CSV sales reports.

---

## Project Structure

```text
ECO-Mart/
├── app.py                     # Flask application factory & entrypoint
├── config.py                  # Environment-driven MySQL & app configuration
├── requirements.txt           # Python dependencies
├── .env.example               # Sample environment variables
├── database/
│   ├── ecocart_db.sql         # Normalized MySQL schema & seed data
│   ├── models.py              # SQLAlchemy ORM models
│   └── seed.py                # Idempotent Python database & asset seeder
├── routes/
│   ├── main.py                # Storefront, shop, search, compare, info pages
│   ├── auth.py                # Login, register, account, addresses, wishlist
│   ├── cart.py                # Cart, coupons, checkout, orders, reviews, PDF
│   ├── eco.py                 # Eco Impact Tracker routes & API
│   └── admin.py               # Admin dashboard & management routes
├── utils/
│   ├── cart_service.py        # Shared cart pricing, discount & shipping logic
│   ├── helpers.py             # Decorators, uploads & eco tier helpers
│   ├── image_generator.py     # Local SVG product/category/banner generator
│   └── pdf_generator.py       # ReportLab PDF invoice builder
├── static/
│   ├── css/style.css          # Green/beige/white theme + dark mode
│   ├── js/main.js             # AJAX cart/wishlist/compare, search & toasts
│   └── images/                # Product, category & banner artwork
├── templates/                 # Jinja2 templates (storefront & admin)
└── tests/
    └── test_ecocart.py        # End-to-end pytest suite
```

---

## Local Installation & Setup (MySQL)

### 1. Create and Activate Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Configure MySQL Database (`ecocart_db`)

Make sure MySQL Server (e.g., MySQL 8.0 / XAMPP / MySQL Workbench) is running.

You can either run the helper script (no `mysql` CLI on PATH required) after creating `.env`:

```powershell
.\.venv\Scripts\python.exe database\init_mysql.py
```

Or import [database/ecocart_db.sql](database/ecocart_db.sql) directly in MySQL Workbench / phpMyAdmin / CLI:

```powershell
mysql -u root -p < database/ecocart_db.sql
```

### 3. Configure `.env`

Copy `.env.example` to `.env` and fill in your local MySQL credentials and a secret key:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:

```ini
SECRET_KEY=your-random-secret-key
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ecocart_db
```

*(Optional quick offline preview without MySQL: set `ALLOW_SQLITE_FALLBACK=true` and leave `DB_PASSWORD` / `DB_HOST` empty in `.env`.)*

### 4. Seed Database & Run the Application

```powershell
python database/seed.py
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

---
  
## Demo Accounts

- **Admin Account**: username `layelkmanoj` / password `Lemuel@123` (access `/admin`)
- **Customer Account**: username `lallu` / password `lallu@123`

---

## Running Tests

```powershell
.\.venv\Scripts\pytest.exe -v
```
