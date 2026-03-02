from django.urls import path
from .views import *

urlpatterns = [
    path("", upload_excel, name="upload_excel"),
    path("login/", unified_login, name="login"),
    path("register/", unified_register, name="register"),
    path("employees/", employee_list, name="employee_list"),
    path("employee/<int:id>/", employee_detail, name="employee_detail"),
    path("employee/<str:emp_id>/trends/", employee_trends, name="employee_trends"),
    path("trends/", all_trends, name="all_trends"),
    path("logout/", logout_view, name="logout"),
    path("about/", about, name="about"),
]