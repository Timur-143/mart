from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, ListView
from .models import Product

class MainView(TemplateView):
    template_name = "main.html"

class AddView(CreateView):
    template_name = "add.html"
    model = Product



class ProdListView(ListView):
    template_name = "list.html"
    model = Product
    context_object_name = "products"