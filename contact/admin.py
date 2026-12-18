from django.contrib import admin
from .models import contact

# Register your models here.

@admin.register(contact)
class contact_details(admin.ModelAdmin):
  list_display =('id','name','email','message','subject','created_at')
  list_filter = ('name','subject')
  search_fields =('name','subject')
  ordering =('-created_at',)