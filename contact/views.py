from django.shortcuts import render,redirect,get_object_or_404
from .models import contact
from django.contrib import messages
# Create your views here.
def home(request):
  if request.method == 'POST':
    name = request.POST.get('name')
    email = request.POST.get('email')
    subject = request.POST.get('subject')
    message = request.POST.get('message')

    contact.objects.create(
      name=name,
      email=email,
      subject=subject,
      message=message
    )
    messages.success(request,"Your details succussfully save!")
    return redirect('home')

  return render(request,'app/home.html')

def contact_list(request):
  data = contact.objects.all()
  return render (request,'app/contact_list.html',{'data':data})


def contact_delete(request, id):
  if request.method == 'POST':
    contact_obj = get_object_or_404(contact,id=id)
    contact_obj.delete()

  return redirect('contact_list')


def contact_edit(request,id):
  contact_upp = get_object_or_404(contact,id=id)
  if request.method == 'POST':
    contact_upp.name = request.POST.get('name')
    contact_upp.email = request.POST.get('email')
    contact_upp.subject = request.POST.get('subject')
    contact_upp.message = request.POST.get('message')

    contact_upp.save()
  return redirect('contact_list')

