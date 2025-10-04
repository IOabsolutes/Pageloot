from django.contrib import admin
from .models import User, Expense


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email']
    search_fields = ['username', 'email']


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'amount', 'date', 'category']
    list_filter = ['category', 'date']
    search_fields = ['title', 'user__username']
    date_hierarchy = 'date'
