from django.shortcuts import render
from .models import Mobilephone
# Create your views here.
def home(request):
    phones = Mobilephone.objects.order_by('pk')[:4]
    return render(request, 'home.html', {'phones': phones})