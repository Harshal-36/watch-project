# Chronos – Watch E-Commerce Store (Django)

Chronos is an online watch store built with **Django 6** and **SQLite**. Customers can browse watches, add them to a cart, check out and track their orders. Staff manage the product catalogue from their own dashboard or from the Django admin.

---

## Features

**Customers**
- Register, log in and log out
- Forgot password, with a 4-digit OTP sent by email
- Browse the shop and view product details
- Cart: add, remove, increase or decrease quantity
- Checkout, order history (**My Orders**), order details and order cancellation
- Static pages: Home, About, Heritage, Careers, Help, Contact (the contact form sends a confirmation email)

**Staff / admin**
- Staff dashboard showing total users and total products
- Add, edit and delete watches (with image upload)
- Full Django admin at `/admin/` for watches, carts, orders, order items and users

---

## Tech stack

| Part | Technology |
|---|---|
| Backend | Python 3.12+ (tested on 3.13), Django 6.0.1 |
| Database | SQLite (`db.sqlite3`) |
| Images | Pillow (product images in `media/`) |
| Config | python-dotenv (`.env` file) |
| Frontend | Django templates, Bootstrap 5, custom CSS |

---

## Project structure

```
eComProjectFolder2/
├── README.md
└── watchProject/              <- run every command from this folder
    ├── manage.py
    ├── requirements.txt
    ├── .env.example           <- copy to .env
    ├── watchProject/          <- settings.py, urls.py
    ├── authApp/               <- register, login, logout, forgot password
    ├── productsApp/           <- shop, cart, checkout, orders (models live here)
    ├── staffApp/              <- staff dashboard and product management
    ├── templates/             <- HTML templates
    ├── static/                <- CSS
    ├── media/                 <- uploaded product images (not in git)
    └── db.sqlite3             <- database (not in git, created by migrate)
```

---

## Installation and setup

### 1. Prerequisites
- [Python 3.12 or newer](https://www.python.org/downloads/) (on Windows, tick **"Add Python to PATH"** during install)
- [Git](https://git-scm.com/downloads)

### 2. Clone the repository
```bash
git clone https://github.com/Harshal-36/watch-project.git
cd watch-project
```

### 3. Create and activate a virtual environment
Create the virtual environment in the repository root:

**Windows (PowerShell)**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks the script, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies
```bash
cd watchProject
pip install -r requirements.txt
```

### 5. Create your `.env` file
```bash
# Windows
copy .env.example .env
# macOS / Linux
cp .env.example .env
```
Open `.env` and set `DJANGO_SECRET_KEY`. You can generate a key with:
```bash
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

Email is **optional**. If `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` are empty, emails such as the forgot-password OTP are printed in the terminal where `runserver` is running, so you can still test every feature. To send real emails through Gmail, set those two values to your Gmail address and a [Gmail App Password](https://myaccount.google.com/apppasswords).

### 6. Create the database
```bash
python manage.py migrate
```
This creates `db.sqlite3` with every table (see the next section).

### 7. Create an admin account
```bash
python manage.py createsuperuser
```

### 8. Run the server
```bash
python manage.py runserver
```

Then open:

| Page | URL |
|---|---|
| Home | http://127.0.0.1:8000/ |
| Register | http://127.0.0.1:8000/auth/register/ |
| Login | http://127.0.0.1:8000/auth/login/ |
| Staff dashboard | http://127.0.0.1:8000/staff/dashboard/ |
| Django admin | http://127.0.0.1:8000/admin/ |

Staff and superuser accounts are taken to the staff dashboard after they log in. Normal users are taken to the home page.

---

## About `db.sqlite3` (the database)

`db.sqlite3` and the `media/` folder are **deliberately left out of git** (see `.gitignore`):
- The database holds real user accounts (emails and password hashes), so it must never go into a public repository.
- A binary database file can't be merged in git and causes conflicts.

### What this means after you clone

A fresh clone has **no database**. Running `python manage.py migrate` (step 6) creates a new, empty `db.sqlite3` with every table. It will contain no users, products or orders, so:
1. Create an admin with `python manage.py createsuperuser`.
2. Log in at `/staff/dashboard/` or `/admin/` and add some watches with images.
3. Register customer accounts at `/auth/register/`.

### Moving your existing data to a new folder or computer

If you want your current users, products and orders in the new copy, choose one of these:

**Option A: copy the files (simplest)**
Copy these from the old `watchProject/` folder into the new `watchProject/` folder (next to `manage.py`):
- `db.sqlite3`
- the `media/` folder (product images)
- `.env` (optional)

Then run `python manage.py migrate` (safe, it only applies anything missing) and `python manage.py runserver`. Everyone can log in with their existing passwords.

**Option B: export and import as JSON**
```bash
# in the OLD project
python manage.py dumpdata --natural-foreign --natural-primary -e contenttypes -e auth.permission -e sessions --indent 2 > data.json

# in the NEW project, after "python manage.py migrate"
python manage.py loaddata data.json
```
Copy the `media/` folder as well so product images appear. Keep `data.json` private, because it contains user data.

### Viewing the database
Open `watchProject/db.sqlite3` in any SQLite viewer (TablePlus, DB Browser for SQLite, DBeaver). There's no server, username or password; just choose the file. The main tables are:
- `auth_user`: users
- `productsApp_watch`: products
- `productsApp_cartmodel`: carts
- `productsApp_ordermodel` and `productsApp_orderitem`: orders

Passwords are stored as hashes. To change one, use `python manage.py changepassword <username>` or the Django admin.

---

## Password rules

When you register, Django's default password rules apply. The password:
- must be at least 8 characters
- can't be too similar to the username or email (for example, `admin` / `admin@123` is rejected)
- can't be a common password
- can't be entirely numbers

---

## Useful commands

| Task | Command |
|---|---|
| Run the server | `python manage.py runserver` |
| Apply migrations | `python manage.py migrate` |
| Make migrations after changing models | `python manage.py makemigrations` |
| Create an admin | `python manage.py createsuperuser` |
| Reset a user's password | `python manage.py changepassword <username>` |
| Check for configuration problems | `python manage.py check` |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'django'` / `'dotenv'` | Activate the virtual environment, then run `pip install -r requirements.txt` |
| `no such table: ...` | Run `python manage.py migrate` |
| Can't log in after cloning | A fresh clone has an empty database. Create a user with `createsuperuser` or register. |
| Product images are missing | Images live in `media/`, which isn't in git. Copy the folder or upload images again. |
| `database is locked` | Close or save any open SQLite viewer that has uncommitted edits |
| Forgot-password OTP email never arrives | With no email settings in `.env`, the OTP is printed in the `runserver` terminal |

---

## Security notes
- Never commit `.env`, `db.sqlite3` or `media/`. They're already listed in `.gitignore`.
- `DEBUG=True` is only for local development. Before deploying, set `DJANGO_DEBUG=False`, use a strong `DJANGO_SECRET_KEY`, and list your domain in `DJANGO_ALLOWED_HOSTS`.
