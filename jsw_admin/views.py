import pandas as pd
import math , re
from django.shortcuts import render, redirect ,get_object_or_404
from .models import *
from .forms import ExcelUploadForm
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.db.models import OuterRef, Subquery, F
from django.utils import timezone
from .forms import ClinicalUpdateForm
from django.db.models import Count
from django.db.models import Avg
from django.views.decorators.cache import never_cache

def clean(val):
    if val is None:
        return None

    # Handle NaN
    if isinstance(val, float) and math.isnan(val):
        return None

    # Handle empty or whitespace strings
    if isinstance(val, str):
        if val.strip() == "":
            return None
        return val.strip()  # optional: trim spaces

    return val

def about(request):
    return render(request, "about.html")


def upload_excel(request):
    

    if request.method == "POST":

        form = ExcelUploadForm(request.POST, request.FILES)

        if  form.is_valid():

            df = pd.read_excel(request.FILES["excel_file"])
            df.columns = ( df.columns.str.strip().str.upper().str.replace(r"\s+", " ", regex=True))
            
            for _, row in df.iterrows():
                emp_id = str(clean(row.get("EMP ID")))
                name = clean(row.get("NAME"))

                emp, created = Employee.objects.get_or_create(emp_id=emp_id)

                if created:
                    emp.name = name
                    emp.set_password(emp_id)
                    emp.save()

                EmployeeHealth.objects.create(
                    employee = emp,
                    emp_id=clean(row.get("EMP ID")),
                    name=clean(row.get("NAME")),
                    age=clean(row.get("AGE")),
                    sex=clean(row.get("SEX")),
                    department=clean(row.get("DEPARTMENT")),
                    year=clean(row.get("YEAR")),

                    height_cms=clean(row.get("HEIGHT IN CMS")),
                    height_mts=clean(row.get("HEIGHT IN MTS")),
                    weight_kgs=clean(row.get("WEIGHT IN KGS")),
                    bmi=clean(row.get("BMI")),

                    inspiration=clean(row.get("INSPIRATION")),
                    expiration=clean(row.get("EXPIRATION")),
                    rr=clean(row.get("R.R")),
                    pulse=clean(row.get("PULSE")),
                    bp=clean(row.get("BP")),
                    ecg=clean(row.get("ECG")),

                    hb=clean(row.get("HB")),
                    twbc=clean(row.get("TWBC")),
                    tpc=clean(row.get("TPC")),

                    blood_group=clean(row.get("BLOOD GROUP")),
                    rbs=clean(row.get("RBS")),

                    total_cholesterol=clean(row.get("T. CHOL")),
                    serum_urea=clean(row.get("S.UREA")),
                    serum_creatinine=clean(row.get("S.CREAT")),

                    urine_protein=clean(row.get("URINE PROT")),
                    urine_sugar=clean(row.get("URINE SUGAR")),

                    chest_xray=clean(row.get("CHEST X RAY INTERPRETATION")),
                    spirometry=clean(row.get("SPIROMETRY")),
                    cast_pus_rbc_if_any=clean(row.get("CAST/PUS CELL/RBC (IF ANY)")),

                    distant_vision_left=clean(row.get("D.V W/0 GLASS (LE)")),
                    distant_vision_right=clean(row.get("D.V W/0 GLASS (RE)")),
                    distant_vision_both=clean(row.get("D.V W/0 GLASS (BE)")),

                    near_vision_left=clean(row.get("N.V W/0 GLASS (LE)")),
                    near_vision_right=clean(row.get("N.V W/0 GLASS (RE)")),
                    near_vision_both=clean(row.get("N.V W/0 GLASS (BE)")),

                    aud_left_500=clean(row.get("X-AIR LEFT(500HZ)")),
                    aud_left_1000=clean(row.get("X-AIR LEFT(1000HZ)")),
                    aud_left_2000=clean(row.get("X-AIR LEFT(2000HZ)")),
                    aud_left_4000=clean(row.get("X-AIR LEFT(4000HZ)")),
                    aud_left_8000=clean(row.get("X-AIR LEFT(8000HZ)")),

                    aud_right_500=clean(row.get("O-RIGHT(500HZ)")),
                    aud_right_1000=clean(row.get("O-RIGHT(1000HZ)")),
                    aud_right_2000=clean(row.get("O-RIGHT(2000HZ)")),
                    aud_right_4000=clean(row.get("O-RIGHT(4000HZ)")),
                    aud_right_8000=clean(row.get("O-RIGHT(8000HZ)")),

                    diagnosis=None,
                    advice=None,
                    fitness_status=None,
                )

            return redirect("upload_excel")
    else:     
        form = ExcelUploadForm()

    current_year = timezone.now().year

    total_employees = (
        EmployeeHealth.objects
        .values("emp_id")
        .distinct()
        .count()
    )

    departments = (
        EmployeeHealth.objects
        .exclude(department__isnull=True)
        .exclude(department="")
        .values("department")
        .distinct()
        .count()
    )

    reports_this_year = EmployeeHealth.objects.filter(
        year=current_year
    ).count()

    alerts = EmployeeHealth.objects.filter(
        fitness_status__isnull=False
    ).exclude(
        fitness_status__iexact="fit"
    ).exclude(
        fitness_status__iexact = "Review Required"
    ).count()

    return render(request, "homepage.html", {
        "form": form,
        "total_employees": total_employees,
        "departments": departments,
        "reports_this_year": reports_this_year,
        "alerts": alerts,
    })

def unified_register(request):
    if request.method == "POST":
        role = request.POST["role"]
        username = request.POST["username"]
        name = request.POST["name"]
        password = request.POST["password"]

        if role == "doctor":
            from .models import Doctor
            d = Doctor(username=username, name=name)
            d.set_password(password)
            d.save()
            return redirect("login")

        elif role == "admin":
            from .models import Admin
            a = Admin(username=username, name=name)
            a.set_password(password)
            a.save()
            return redirect("login")

    return render(request, "register.html")

def unified_login(request):
    if request.method == "POST":
        role = request.POST["role"]
        username = request.POST.get("login_user")
        password = request.POST.get("login_pass")

        if role == "employee":
            from .models import Employee
            try:
                user = Employee.objects.get(emp_id=username, is_active=True)
                if not user.check_password(password):
                    raise Exception()
                request.session["employee_id"] = user.id

                if user.must_change_password:
                    return redirect("change_password")

                return redirect("upload_excel")

            except:
                return render(request, "login.html", {"error": "Invalid credentials"})

        elif role == "doctor":
            from .models import Doctor
            try:
                d = Doctor.objects.get(username=username)
                if not d.check_password(password):
                    raise Exception()
                request.session["doctor_id"] = d.id
                return redirect("upload_excel")
            except:
                return render(request, "login.html", {"error": "Invalid credentials"})

        elif role == "admin":
            from .models import Admin
            try:
                a = Admin.objects.get(username=username)
                if not a.check_password(password):
                    raise Exception()
                request.session["admin_id"] = a.id
                return redirect("upload_excel")
            except:
                return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


def extract_number(emp_id):
    match = re.search(r'\d+', emp_id)
    return int(match.group()) if match else 0


def employee_list(request):
    employees = []
    seen = set()

    qs = EmployeeHealth.objects.all()

    for e in qs:
        if e.emp_id not in seen:
            employees.append(e)
            seen.add(e.emp_id)

    # Sort by numeric part of emp_id
    employees.sort(key=lambda e: extract_number(e.emp_id))

    # Convert to tuple list for template
    employees = [(e.id, e.emp_id, e.name, e.age, e.department) for e in employees]

    return render(request, "employee_list.html", {"employees": employees})


def employee_detail(request, id):
    base_record = get_object_or_404(EmployeeHealth, id=id)
    records = EmployeeHealth.objects.filter(emp_id=base_record.emp_id).order_by("-year")
    years = records.values_list("year", flat=True).distinct()

    selected_year = request.GET.get("year")
    if selected_year:
        record = records.filter(year=selected_year).first()
    else:
        record = records.first()

    if request.method == "POST":
        form = ClinicalUpdateForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect(request.path + f"?year={record.year}")
    else:
        form = ClinicalUpdateForm(instance=record)

    return render(request, "employee_detail.html", {
        "employee": record,
        "years": years,
        "selected_year": selected_year,
        "form": form,
    })

def employee_trends(request, emp_id):
    current_year = timezone.now().year

    records = (
        EmployeeHealth.objects
        .filter(emp_id=emp_id, year__gte=current_year - 9)  # last 10 years including current
        .order_by("year")
    )

    latest = records.last()

    return render(request, "employee_trends.html", {
        "records": records,
        "latest": latest,
    })

def all_trends(request, emp_id=None):
    year = request.GET.get("year")
    dept = request.GET.get("department")

    records = EmployeeHealth.objects.all()

    if emp_id:
        records = records.filter(emp_id=emp_id)

    if year:
        records = records.filter(year=year)

    if dept:
        records = records.filter(department=dept)

    records = records.order_by("emp_id", "year")

    latest = records.last()

    years = EmployeeHealth.objects.values_list("year", flat=True).distinct().order_by("-year")
    departments = EmployeeHealth.objects.values_list("department", flat=True).distinct()

    return render(request, "all_trends.html", {
        "records": records,
        "latest": latest,
        "years": years,
        "departments": departments,
        "selected_year": year,
        "selected_dept": dept,
    })

def logout_view(request):
    logout(request)
    return redirect("login")