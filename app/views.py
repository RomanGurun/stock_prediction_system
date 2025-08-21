# import sys
# import os
# import numpy as np
# import joblib
# from django.shortcuts import render
# from .models import StockLog

# # Setup base and model directories
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# MODEL_DIR = os.path.join(BASE_DIR, "model", "saved_models")

# # Add model directory to system path
# sys.path.append(os.path.join(BASE_DIR, "model"))

# # Import the regression model and scaler
# from model.Regression import MultiLinearRegression, DataScaler


# def get_available_companies():
#     """Fetch available company names from saved model files."""
#     files = os.listdir(MODEL_DIR)
#     model_files = [f for f in files if f.endswith("_model.pkl")]
#     return [f.replace("_model.pkl", "") for f in model_files]


# def home(request):
#     data = {}
#     company_names = get_available_companies()
#     logs = StockLog.objects.all().order_by('-id')[:10]

#     if request.method == "POST":
#         print("POST request received!")
#         print("Received Data:", request.POST)

#         try:
#             # Read form values
#             company_name = request.POST.get("company")
#             open_val = request.POST.get("open")
#             high_val = request.POST.get("high")
#             low_val = request.POST.get("low")
#             vol_val = request.POST.get("vol")  # ✅ Fixed case: 'vol' not 'Vol'

#             # Convert values to float
#             open_val = float(open_val) if open_val else None
#             high_val = float(high_val) if high_val else None
#             low_val = float(low_val) if low_val else None
#             vol_val = float(vol_val) if vol_val else None

#             print(f"Company: {company_name}, Open: {open_val}, High: {high_val}, Low: {low_val}, Vol: {vol_val}")

#             # Check for missing input
#             if not company_name or None in [open_val, high_val, low_val, vol_val]:
#                 raise ValueError("Missing input values!")

#             # Prepare paths to model and scaler
#             scaler_path = os.path.join(MODEL_DIR, f"{company_name}_scaler.pkl")
#             model_path = os.path.join(MODEL_DIR, f"{company_name}_model.pkl")

#             if not os.path.exists(scaler_path) or not os.path.exists(model_path):
#                 data["error"] = f"Model or scaler missing for {company_name}. Please try another company."
#                 return render(request, "home.html", {"data": data, "companies": company_names, "logs": logs})

#             # Load model and scaler
#             scaler = joblib.load(scaler_path)
#             model = joblib.load(model_path)

#             # Prepare input and predict
#             X = np.array([[open_val, high_val, low_val, vol_val]])
#             X_scaled = scaler.transform(X)
#             result = model.predict(X_scaled)[0]

#             # Calculate change
#             percentage_change = ((result - open_val) / open_val) * 100
#             difference = result - open_val

#             print(f"Prediction: {result}, % Change: {percentage_change:.2f}, Difference: {difference:.2f}")

#             # Save to database
#             StockLog.objects.create(
#                 company=company_name,
#                 open_price=open_val,
#                 high_price=high_val,
#                 low_price=low_val,
#                 volume=vol_val,
#                 result=result,
#                 percentage_change=percentage_change,
#                 difference=difference,
#             )
#             print("Data saved to database!")

#             # Prepare data for template
#             data = {
#                 "company": company_name,
#                 "open": open_val,
#                 "high": high_val,
#                 "low": low_val,
#                 "vol": vol_val,
#                 "result": f"{result:.2f}",
#                 "percentage_change": f"{percentage_change:.2f}",
#                 "difference": f"{difference:.2f}",
#             }

#         except Exception as e:
#             data["error"] = f"Error: {str(e)}"
#             print("Error:", str(e))

#     return render(request, "home.html", {"data": data, "companies": company_names, "logs": logs})


# def stocklogs_view(request):
#     datastocklog = StockLog.objects.all()
#     return render(request, "stockhistory.html", {"stocklog": datastocklog})







# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required

# # Signup
# def signup_view(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already taken")
#         else:
#             User.objects.create_user(username=username, password=password)
#             messages.success(request, "Account created! Please login.")
#             return redirect("login")

#     return render(request, "signup.html")


# # Login
# def login_view(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")
#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             login(request, user)
#             return redirect("home")
#         else:
#             messages.error(request, "Invalid credentials")

#     return render(request, "login.html")


# # Home (requires login)

# @login_required
# def home(request):
#     username = request.session.get("username", None)
#     if not username:
#         return redirect("login")

#     companies = ["ADBL", "BPCL", "CHCL", "EBL", "NABIL", "NBL", "NMB", "SCB", "SHL"]
#     return render(request, "home.html", {
#         "username": username,
#         "companies": companies
#     })


    
# # Change Password
# @login_required
# def change_password(request):
#     if request.method == "POST":
#         new_password = request.POST.get("new_password")
#         request.user.set_password(new_password)
#         request.user.save()
#         update_session_auth_hash(request, request.user)  # Keep user logged in
#         messages.success(request, "Password updated successfully!")
#         return redirect("home")

#     return render(request, "change_password.html")


# # Logout
# @login_required
# def logout_view(request):
#     logout(request)
#     return redirect("login")

# # ==============================gpt ==================
# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required

# # Signup
# def signup_view(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists!")
#         else:
#             user = User.objects.create_user(username=username, password=password)
#             user.save()
#             messages.success(request, "Account created successfully! Please login.")
#             return redirect("login")

#     return render(request, "signup.html")


# # Login
# def login_view(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)   # Django handles session automatically
#             return redirect("home")
#         else:
#             messages.error(request, "Invalid username or password")

#     return render(request, "login.html")


# # Home
# @login_required(login_url="login")
# def home(request):
#     return render(request, "home.html", {"username": request.user.username})


# # Change Password
# @login_required(login_url="login")
# def change_password(request):
#     if request.method == "POST":
#         new_password = request.POST.get("new_password")
#         request.user.set_password(new_password)
#         request.user.save()
#         messages.success(request, "Password updated successfully! Please login again.")
#         return redirect("login")

#     return render(request, "change_password.html")


# # Logout
# def logout_view(request):
#     logout(request)
#     return redirect("login")

#===================== BEFORE CODE =================================
import sys
import os
import numpy as np
import joblib
from django.shortcuts import render
from .models import StockLog
from decimal import Decimal

# Setup base and model directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model", "saved_models")

# Add model directory to system path
sys.path.append(os.path.join(BASE_DIR, "model"))

# Import the regression model and scaler
from model.Regression import MultiLinearRegression, DataScaler


def get_available_companies():
    """Fetch available company names from saved model files."""
    files = os.listdir(MODEL_DIR)
    model_files = [f for f in files if f.endswith("_model.pkl")]
    return [f.replace("_model.pkl", "") for f in model_files]

def home(request):
    username = request.session.get("username", None)
    if not username:
        return redirect("login")

    data = {}
    company_names = get_available_companies()  # load companies dynamically
    logs = StockLog.objects.all().order_by('-id')[:1]  # show latest log

    if request.method == "POST":
        try:
            print("POST request received:", request.POST) 
            company_name = request.POST.get("company")
            open_val = Decimal(request.POST.get("open"))
            high_val = Decimal(request.POST.get("high"))
            low_val = Decimal(request.POST.get("low"))
            vol_val = Decimal(request.POST.get("vol"))

            scaler_path = os.path.join(MODEL_DIR, f"{company_name}_scaler.pkl")
            model_path = os.path.join(MODEL_DIR, f"{company_name}_model.pkl")

            if not os.path.exists(scaler_path) or not os.path.exists(model_path):
                data["error"] = f"Model or scaler missing for {company_name}."
            else:
                scaler = joblib.load(scaler_path)
                model = joblib.load(model_path)

                X = np.array([[open_val, high_val, low_val, vol_val]], dtype=float)
                X_scaled = scaler.transform(X)

                result = Decimal(str(model.predict(X_scaled)[0]))
                percentage_change = ((result - open_val) / open_val) * 100
                difference = result - open_val

                # Save to DB
                StockLog.objects.create(
                    company=company_name,
                    open_price=open_val,
                    high_price=high_val,
                    low_price=low_val,
                    volume=vol_val,
                    result=result,
                    percentage_change=Decimal(str(percentage_change)),
                    difference=Decimal(str(difference)),
                )

                logs = StockLog.objects.all().order_by('-id')[:1]

                data = {
                    "company": company_name,
                    "open": open_val,
                    "high": high_val,
                    "low": low_val,
                    "vol": vol_val,
                    "result": f"{result:.2f}",
                    "percentage_change": f"{percentage_change:.2f}",
                    "difference": f"{difference:.2f}",
                }

        except Exception as e:
            data["error"] = f"Error: {str(e)}"

    return render(request, "home.html", {
        "username": username,
        "companies": company_names,
        "logs": logs,
        "data": data,
    })

# def home(request):
#     username = request.session.get("username", None)
#     if not username:
#         return redirect("login")

#     data = {}
#     company_names = get_available_companies()  # from model files
#     logs = StockLog.objects.all().order_by('-id')[:1]  # ✅ show only the latest log

#     if request.method == "POST":
#         try:
#             print("POST request received:", request.POST) 
#             company_name = request.POST.get("company")
#             open_val = Decimal(request.POST.get("open"))
#             high_val = Decimal(request.POST.get("high"))
#             low_val = Decimal(request.POST.get("low"))
#             vol_val = Decimal(request.POST.get("vol"))
#             print("Got values:", company_name, open_val)  # ✅ confirm values


#             scaler_path = os.path.join(MODEL_DIR, f"{company_name}_scaler.pkl")
#             model_path = os.path.join(MODEL_DIR, f"{company_name}_model.pkl")

#             if not os.path.exists(scaler_path) or not os.path.exists(model_path):
#                 data["error"] = f"Model or scaler missing for {company_name}."
#             else:
#                 scaler = joblib.load(scaler_path)
#                 model = joblib.load(model_path)

#                 X = np.array([[open_val, high_val, low_val, vol_val]])
#                 X_scaled = scaler.transform(X)
#                 # result = model.predict(X_scaled)[0]
#                # Prediction result is still a float → wrap it in Decimal
#                # Prediction result is still a float → wrap it in Decimal
#                 result = Decimal(str(model.predict(X_scaled)[0]))
               
#                 percentage_change = ((result - open_val) / open_val) * 100
#                 difference = result - open_val

#                 # Save to DB
#                 StockLog.objects.create(
#                   company=company_name,
#                  open_price=open_val,
#                 high_price=high_val,
#                 low_price=low_val,
#                volume=vol_val,
#                 result=result,
#                 percentage_change=Decimal(str(percentage_change)),
#                  difference=Decimal(str(difference)),
#                     )

#                 # Refresh logs → latest entry only
#                 logs = StockLog.objects.all().order_by('-id')[:1]

#                 data = {
#                     "company": company_name,
#                     "open": open_val,
#                     "high": high_val,
#                     "low": low_val,
#                     "vol": vol_val,
#                     "result": f"{result:.2f}",
#                     "percentage_change": f"{percentage_change:.2f}",
#                     "difference": f"{difference:.2f}",
#                 }

#         except Exception as e:
#             data["error"] = f"Error: {str(e)}"

#     return render(request, "home.html", {
#         "username": username,
#         "companies": company_names,
#         "logs": logs,
#         "data": data,
#     })


def stocklogs_view(request):
    datastocklog = StockLog.objects.all()
    return render(request, "stockhistory.html", {"stocklog": datastocklog})

#===================== BEFORE CODE =================================

import sqlite3
import os
from django.shortcuts import render, redirect
from django.contrib import messages

# Path for custom DB
DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

# Initialize DB
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()


# ---------------- SIGNUP ----------------
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")
        except sqlite3.IntegrityError:
            messages.error(request, "Username already exists!")
        finally:
            conn.close()

    return render(request, "signup.html")


# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            request.session["username"] = username  # save in session
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# ---------------- HOME ----------------
# def home(request):
#     username = request.session.get("username", None)
    
#     if not username:
#         return redirect("login")

#     companies = ["ADBL", "BPCL", "CHCL", "EBL", "NABIL", "NBL", "NMB", "SCB", "SHL"]

#     return render(request, "home.html", {
#         "username": username,
#         "companies": companies
#     })
    
    


# ---------------- CHANGE PASSWORD ----------------
def change_password(request):
    username = request.session.get("username", None)
    if not username:
        return redirect("login")

    if request.method == "POST":
        new_password = request.POST.get("new_password")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET password=? WHERE username=?", (new_password, username))
        conn.commit()
        conn.close()

        messages.success(request, "Password updated successfully!")
        return redirect("home")

    return render(request, "change_password.html")


# ---------------- LOGOUT ----------------
def logout_view(request):
    try:
        del request.session["username"]
    except KeyError:
        pass
    return redirect("login")


# ---------------- STOCK LOGS ----------------
# def stocklogs_view(request):
#     return render(request, "stocklogs.html")

def stocklogs_view(request):
    datastocklog = StockLog.objects.all()
    return render(request, "stockhistory.html", {"stocklog": datastocklog})










# from django.shortcuts import render

# def stocklogs_view(request):
#     return render(request, "stocklogs.html")
