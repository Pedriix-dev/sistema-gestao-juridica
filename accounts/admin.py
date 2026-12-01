from django.contrib import admin
from accounts.models import CustomerUser


# registro do usuário no admin, só pra eu conferir os níveis
class CustomerUserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "nivel", "is_active")
    list_filter = ("nivel", "is_active")


admin.site.register(CustomerUser, CustomerUserAdmin)