from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('contact-list/',views.contact_list ,name='contact_list'),
    path('delete-contact/<int:id>',views.contact_delete,name='contact_delete'),
    path("edit-contact/<int:id>",views.contact_edit, name="contact_edit"),
]
