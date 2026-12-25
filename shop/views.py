from django.shortcuts import render
from .models import Mobilephone
from .models import Store
from .models import Brand
from django.core.paginator import Paginator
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

def catalog(request):
    sort = request.GET.get('sort', 'asc')
    order = '-price' if sort == 'desc' else 'price'
    phones = Mobilephone.objects.order_by(order, 'pk')
    low = request.GET.get('min', '')
    high = request.GET.get('max', '')
    selected_colors = request.GET.getlist('color')
    if low.isdigit():
        phones = phones.filter(price__gte=low)
    if high.isdigit():
        phones = phones.filter(price__lte=high)
    if selected_colors:
        phones = phones.filter(color__in=selected_colors)
    colors = Mobilephone.objects.values_list('color', flat=True).distinct().order_by('color')
    params = request.GET.copy()
    params.pop('page', None)
    selected_brands = [b for b in request.GET.getlist('brand') if b.isdigit()]
    if selected_brands:
        phones = phones.filter(brand__in=selected_brands)
    brands = Brand.objects.order_by('brand_name')
    ram= Mobilephone.objects.values_list('ram', flat=True).distinct().order_by('ram')
    selected_ram = request.GET.getlist('ram')
    if selected_ram:
        phones = phones.filter(ram__in=selected_ram)
    storage= Mobilephone.objects.values_list('phone_storage', flat=True).distinct().order_by('phone_storage')
    selected_storage = request.GET.getlist('storage')
    if selected_storage:
        phones = phones.filter(phone_storage__in=selected_storage)
    page = Paginator(phones, 18).get_page(request.GET.get('page'))
    return render(request, 'catalog.html', {'page': page, 
    'sort': sort,
    'colors': colors,
    'brands': brands,
    'selected_colors': selected_colors,
    'selected_brands': selected_brands,
    'ram':ram,
    'selected_ram':selected_ram,
    'storage':storage,
    'selected_storage':selected_storage,
    'query': params.urlencode(),})