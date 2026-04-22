from django.contrib import admin
from .models import todoModel

# Register your models here.



@admin.register(todoModel)
class todoAdmin(admin.ModelAdmin):
    list_display = ['id','title','completed']

