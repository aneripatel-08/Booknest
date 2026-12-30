# 📚 BookNest — Smart Online Book Buy, Rent & Management Platform

<p align="center">
  <a href="https://aneripatel-08.github.io/Booknest/">
    <img src="https://img.shields.io/badge/🌐%20Live%20UI%20Demo-Open%20BookNest-D97706?style=for-the-badge" alt="Live UI Demo" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/PostgreSQL-Ready-336791?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Razorpay-Integrated-02042B?style=for-the-badge&logo=razorpay&logoColor=white" alt="Razorpay" />
</p>

> **BookNest** is a warm, modern full-stack web application built with **Django, PostgreSQL, and Razorpay** that lets readers **browse, buy, and rent books monthly** — complete with an **Admin Analytics Dashboard** for inventory, users, orders, and rent tracking.

---

## 🔗 Quick Links

| Resource | Link |
| :--- | :--- |
| 🌐 **Live Interactive UI Demo** | **[https://aneripatel-08.github.io/Booknest/](https://aneripatel-08.github.io/Booknest/)** |
| 💻 **Source Code Repository** | [github.com/aneripatel-08/Booknest](https://github.com/aneripatel-08/Booknest) |
| 👩‍💻 **Developer Profile** | [github.com/aneripatel-08](https://github.com/aneripatel-08) |

> **Note:** GitHub Pages hosts an interactive client-side UI preview (`docs/index.html`) demonstrating BookNest's storefront, search/filter, Buy vs. Rent cart, simulated Razorpay checkout, orders, and Chart.js Admin Dashboard. The full Django + PostgreSQL backend lives right in this repository.

---

## ✨ Key Features

- **Dual Mode Catalog (Buy & Rent):** Browse books across 8 curated genres with search, mode filters, sorting, stock badges, and ISBN metadata.
- **Flexible Monthly Rentals:** Choose 1, 2, 3, or 6-month rental plans with automatic pricing calculation and return due-date tracking.
- **Shopping Cart & Order Checkout:** Persistent cart, quantity management, and **Razorpay Test Payment Gateway** integration with signature verification.
- **User Accounts & Notifications:** Custom user model (`accounts.User`), registration/login, profile management, order history, and optional SMTP email notifications.
- **Admin Operations Dashboard:**
  - Revenue, active user, total books, and active rental KPIs
  - Low-stock inventory alerts & CRUD management for books and categories
  - Order management, rent tracking, user management, and sales analytics reports

---

## 🛠 Tech Stack

- **Backend:** Python, Django, `python-dotenv`, Razorpay SDK
- **Database:** PostgreSQL
- **Frontend:** HTML5, CSS3 (Custom Warm Design System), JavaScript, Lucide Icons, Chart.js
- **Hosting (Live UI Preview):** GitHub Pages (`/docs`)

---

## 📁 Project Structure

```text
Booknest/
├── accounts/          # Custom User auth, register, login, profile
├── books/             # Books, categories, filtering & seed_data command
├── bookswap/          # Django project settings, URLs, WSGI/ASGI
├── cart/              # Shopping cart logic & context processors
├── core/              # Splash/home views & email notifications
├── dashboard/         # Admin panel, analytics, inventory & rent tracking
├── orders/            # Checkout, orders & RentDetail tracking
├── payments/          # Razorpay payment gateway & verification
├── static/            # CSS stylesheets & JS assets
├── templates/         # Shared layout, navbar, footer & home templates
├── docs/              # Live Interactive UI Demo (GitHub Pages)
├── .env.example       # Safe environment variable template
├── manage.py
└── requirements.txt
```

---

## 🚀 Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/aneripatel-08/Booknest.git
cd Booknest

# 2. Create & activate a virtual environment
python -m venv venv
venv\Scripts\activate   # Windows (use `source venv/bin/activate` on macOS/Linux)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
copy .env.example .env  # Fill in PostgreSQL, DJANGO_SECRET_KEY & optional Razorpay/SMTP keys

# 5. Run migrations & seed sample data
python manage.py migrate
python manage.py seed_data

# 6. Start the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser!

### Demo Accounts (created by `seed_data`)
- **Admin:** `admin` / `admin123`
- **Reader:** `rahul_reads` / `user123`

---

## ☁️ Deploy the Live Django Backend (Optional — Free on Render)

This repo already includes **`Procfile`**, **`build.sh`**, **`render.yaml`**, and a clean **`requirements.txt`** for deploying the real Python/Django backend:
1. Push this repo to GitHub.
2. Go to [render.com](https://render.com) → **New → Blueprint** → select `aneripatel-08/Booknest`.
3. Render automatically installs dependencies, runs migrations + `seed_data`, and launches BookNest with a live HTTPS URL!

---

## 🔒 Security Note

Never commit your `.env` file, real Razorpay keys, database passwords, or email app passwords. This repository uses `.env.example` and environment variables across `bookswap/settings.py`.

---

## 👩‍💻 Author

**Aneri Patel** — Master's Student | Aspiring Data Analyst & Developer  
📍 Ahmedabad, Gujarat, India  
🔗 [GitHub Profile](https://github.com/aneripatel-08) • [MedBot AI Project](https://github.com/aneripatel-08/medbot-AI-helthcare-assistant)
