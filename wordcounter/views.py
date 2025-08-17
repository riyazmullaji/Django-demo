from django.shortcuts import render
from .forms import *
import requests
from bs4 import BeautifulSoup
from collections import Counter
from string import punctuation
from .models import *

def index(request):
    form = inputform()
    if request.method == "POST":
        url = request.POST.get('url')
        if Mail.objects.filter(url=url).exists():
            query = Mail.objects.get(url=url)
            most_common = query.words   # already JSON (list of tuples)
            context = {'words': most_common, 'url': url}
            return render(request, 'send.html', context)
        else:
            r = requests.get(url)
            soup = BeautifulSoup(r.content, "html.parser")
            text = (''.join(s.findAll(text=True)) for s in soup.findAll('p'))
            c = Counter((x.rstrip(punctuation).lower() for y in text for x in y.split()))
            most_common = c.most_common(10)  # top 10 words
            Mail.objects.create(url=url, words=most_common)
            context = {'words': most_common, 'url': url}
            return render(request, 'send.html', context)
    context = {'form': form}
    return render(request, 'home.html', context)
