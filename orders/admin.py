from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Food, Order

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category')  # show category in admin list

admin.site.register(Order)

