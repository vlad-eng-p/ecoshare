from django.contrib import admin
from .models import User, Resource, Loan, Review

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'owner', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('id', 'resource', 'requester', 'status', 'start_date', 'end_date')
    list_filter = ('status',)
    search_fields = ('resource__name', 'requester__username')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'loan', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('comment',)