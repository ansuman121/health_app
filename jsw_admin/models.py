from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.

class EmployeeHealth(models.Model):
    # Basic details
    employee = models.ForeignKey("Employee", on_delete=models.CASCADE, related_name="records",null=True, blank=True)
    emp_id = models.CharField(max_length=20)  # remove unique

    uploaded_at = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    sex = models.CharField(max_length=10,null=True)
    department = models.CharField(max_length=100,null=True)
    year = models.IntegerField()

    # Anthropometry
    height_cms = models.FloatField(null=True, blank=True)
    height_mts = models.FloatField(null=True, blank=True)

    height_mts = models.FloatField(null=True, blank=True)
    weight_kgs = models.FloatField(null=True, blank=True)
    bmi = models.FloatField(null=True, blank=True)

    # Vitals
    inspiration = models.IntegerField(null=True, blank=True)
    expiration = models.IntegerField(null=True, blank=True)
    rr = models.IntegerField(null=True, blank=True)
    pulse = models.IntegerField(null=True, blank=True)
    bp = models.CharField(max_length=20, null=True, blank=True)
    ecg = models.CharField(max_length=200, null=True, blank=True)

    # Hematology
    hb = models.FloatField(null=True, blank=True)
    twbc = models.IntegerField(null=True, blank=True)
    tpc = models.IntegerField(null=True, blank=True)

    # Blood & Sugar
    blood_group = models.CharField(max_length=10, null=True, blank=True)
    rbs = models.FloatField(null=True, blank=True)

    # Biochemistry
    total_cholesterol = models.FloatField(null=True, blank=True)
    serum_urea = models.FloatField(null=True, blank=True)
    serum_creatinine = models.FloatField(null=True, blank=True)

    # Urine examination
    urine_protein = models.CharField(max_length=50, null=True, blank=True)
    urine_sugar = models.CharField(max_length=50, null=True, blank=True)

    # Radiology
    chest_xray = models.TextField(null=True, blank=True)
    spirometry = models.TextField(null=True,blank=True)
    cast_pus_rbc_if_any = models.TextField(null=True,blank=True)

    # Vision test
    distant_vision_left = models.CharField(max_length=50, null=True, blank=True)
    distant_vision_right = models.CharField(max_length=50, null=True, blank=True)
    distant_vision_both = models.CharField(max_length=50, null=True, blank=True)

    near_vision_left = models.CharField(max_length=50, null=True, blank=True)
    near_vision_right = models.CharField(max_length=50, null=True, blank=True)
    near_vision_both = models.CharField(max_length=50, null=True, blank=True)

    # Audiometry – LEFT ear
    aud_left_500 = models.FloatField(null=True, blank=True)
    aud_left_1000 = models.FloatField(null=True, blank=True)
    aud_left_2000 = models.FloatField(null=True, blank=True)
    aud_left_4000 = models.FloatField(null=True, blank=True)
    aud_left_8000 = models.FloatField(null=True, blank=True)

    # Audiometry – RIGHT ear
    aud_right_500 = models.FloatField(null=True, blank=True)
    aud_right_1000 = models.FloatField(null=True, blank=True)
    aud_right_2000 = models.FloatField(null=True, blank=True)
    aud_right_4000 = models.FloatField(null=True, blank=True)
    aud_right_8000 = models.FloatField(null=True, blank=True)

    # Clinical remarks
    diagnosis = models.TextField(null=True, blank=True)
    advice = models.TextField(null=True, blank=True)
    fitness_status = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.department}, {self.year})"


class Employee(models.Model):
    emp_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    must_change_password = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    def set_password(self, raw):
        self.password = make_password(raw)

    def check_password(self, raw):
        return check_password(raw, self.password)


class Doctor(models.Model):
    username = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=255)

    def set_password(self, raw):
        self.password = make_password(raw)

    def check_password(self, raw):
        return check_password(raw, self.password)


class Admin(models.Model):
    username = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=255)

    def set_password(self, raw):
        self.password = make_password(raw)

    def check_password(self, raw):
        return check_password(raw, self.password)

@property
def health_index(self):
    score = 0
    if self.bmi and 18.5 <= self.bmi <= 25:
        score += 1
    if self.bp_systolic and self.bp_systolic < 130:
        score += 1
    if self.pulse and 60 <= self.pulse <= 100:
        score += 1
    return score