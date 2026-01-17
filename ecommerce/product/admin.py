from django.contrib import admin
from .models import Product, UserInfo
# Register your models here.
admin.site.register(Product)
admin.site.register(UserInfo)
admin.site.site_header = "Pandey Cold Drink Admin"
admin.site.site_title = "Pandey Cold Drink Admin Portal"    