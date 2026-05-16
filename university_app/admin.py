from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Department, Engineering, Management, Law, FireSafety

admin.site.register(Department)
admin.site.register(Engineering)
admin.site.register(Management)
admin.site.register(Law)
admin.site.register(FireSafety)