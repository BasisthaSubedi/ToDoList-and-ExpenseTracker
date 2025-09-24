
# My Django Project

This is a Django project built with Python and Django.  

---

## 🚀 Setup & Run Instructions

These instructions assume you have **Python 3** installed on your Mac.

---

### 1. Clone or download the project

```bash
cd ~/Desktop
git clone <your-repo-url>
cd myproject
````

> Or if you manually uploaded, just make sure the `myproject` folder is on your Desktop.

---

### 2. Create a virtual environment

Inside your project folder:

```bash
python3 -m venv venv
```

> This creates a new folder `venv` with the Python environment.

---

### 3. Activate the virtual environment

```bash
source venv/bin/activate
```

> You should now see `(venv)` in your terminal prompt.

---

### 4. Install dependencies

If you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

If not, install Django manually:

```bash
pip install django
```

> You can also add any other libraries your project needs.

---

### 5. Run Django server

```bash
python manage.py runserver
```

You should see:

```
Starting development server at http://127.0.0.1:8000/
```

Open this URL in your browser to view the project.

---

### 6. Access URLs

* **To-Do List:** [http://127.0.0.1:8000/todo/](http://127.0.0.1:8000/todo/)
* **Expense Tracker:** [http://127.0.0.1:8000/expenses/](http://127.0.0.1:8000/expenses/)
* **Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
