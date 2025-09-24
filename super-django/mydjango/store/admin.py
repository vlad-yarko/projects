from django.contrib import admin
from .models import Product, Customer, Faculty


class ProductAdmin(admin.ModelAdmin):
    list_display = ["pk", "name"]
    list_filter = ["name"]
    search_fields = ["name"]


class CustomerAdmin(admin.ModelAdmin):
    list_display = ["pk", "first_name"]
    list_filter = ["first_name"]
    search_fields = ["first_name"]
    
    
class FacultyAdmin(admin.ModelAdmin):
    list_display = ["name", "founded_yeah", "count"]
    list_filter = ["founded_yeah"]
    search_fields = ["name"]


admin.site.register(Product, ProductAdmin)
admin.site.register(Customer, CustomerAdmin)
admin.site.register(Faculty, FacultyAdmin)
