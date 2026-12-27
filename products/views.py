from django.shortcuts import render
from .mock_data import PRODUCTS
from django.http import HttpResponse


# Create your views here.
def home_view(request):
    query=request.GET.get('search')
    
    if query:
        product_list=[product for product in PRODUCTS if query.lower() in product['name'].lower()]
    else:
        product_list=PRODUCTS
        
    context={
        'products':product_list
    }
    return render(request,'home.html',context)

def about_view(request):
    return render(request,'about.html')

def contact_view(request):
    return render(request,'contact.html')

def details_view(request,product_id):
    context={}
    
    for product in PRODUCTS:
        if product['id']==product_id:
            context['product']=product
            break
    else:
        context['error']='404 | BOOK NOT FOUND'
    return render(request,'details.html',context)