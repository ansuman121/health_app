from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import *

@admin.register(EmployeeHealth)
class EmployeeHealthAdmin(admin.ModelAdmin):
    list_display = ("emp_id", "name", "department", "year", "fitness_status")
    search_fields = ("emp_id", "name", "department")
    list_filter = ("department", "year", "fitness_status")

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("emp_id", "name", "is_active", "must_change_password")
    search_fields = ("emp_id", "name")
    list_filter = ("is_active",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("username", "name")
    search_fields = ("username", "name")


@admin.register(Admin)
class AdminAdmin(admin.ModelAdmin):
    list_display = ("username", "name")
    search_fields = ("username", "name")