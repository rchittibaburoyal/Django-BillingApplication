from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import Product_Form
from .models import Product


# -------------------- ADD PRODUCT --------------------
class ProductsAddView(LoginRequiredMixin, View):
    login_url = '/'

    def get(self, request):
        form = Product_Form()
        return render(request, 'products_add.html', {'product_form': form})

    def post(self, request):
        form = Product_Form(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('products')

        return render(request, 'products_add.html', {'product_form': form})


# -------------------- LIST PRODUCTS --------------------
class ProductsListView(LoginRequiredMixin, View):
    login_url = '/'

    def get(self, request):
        products = Product.objects.all()
        return render(request, 'products.html', {'all_products': products})


# -------------------- DELETE PRODUCT --------------------
class ProductDeleteView(LoginRequiredMixin, View):
    login_url = '/'

    def post(self, request, id):
        product = get_object_or_404(Product, id=id)
        product.delete()
        return redirect('products')


# -------------------- UPDATE PRODUCT --------------------
class ProductUpdateView(LoginRequiredMixin, View):
    login_url = '/'

    def get(self, request, id):
        product = get_object_or_404(Product, id=id)
        form = Product_Form(instance=product)
        return render(request, 'products_add.html', {'product_form': form})

    def post(self, request, id):
        product = get_object_or_404(Product, id=id)
        form = Product_Form(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            return redirect('products')

        return render(request, 'products_add.html', {'product_form': form})
