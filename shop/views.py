from django.shortcuts import render
from .models import Mobilephone
from .models import Store
# Create your views here.
def home(request):
    phones = Mobilephone.objects.order_by('pk')[:4]
    return render(request, 'home.html', {'phones': phones})

def stores(request):
    selected = request.GET.getlist('city')
    cities = Store.objects.values_list('city', flat=True).distinct().order_by('city')

    stores = Store.objects.all()
    if selected:
        stores = stores.filter(city__in=selected)

    return render(request, 'stores.html', {
        'stores': stores,
        'cities': cities,
        'selected': selected,
    })