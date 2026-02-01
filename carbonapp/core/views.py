import requests
from django.shortcuts import render, redirect
from datetime import datetime
from .models import CarbonLookup
from .utils import map_desription_to_index
def home(request):
    if request.method == 'POST':
        date_str = request.POST.get('date')

        url = f"https://api.carbonintensity.org.uk/intensity/{date_str}"
        resp = requests.get(url).json()
        print(resp)
        intensity = resp['data'][0]['intensity']['index']
        index_value = map_desription_to_index(intensity)

        CarbonLookup.objects.create(date=date_str, desription=intensity, index_value=index_value)

        return redirect('home')
    
    history = CarbonLookup.objects.all().order_by('-date', '-id')
    return render(request, 'home.html', {'history': history})
# Create your views here.
