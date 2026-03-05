from django.shortcuts import render, redirect
from .models import Product


# Display all products
def product_list(request):
    products = Product.objects.all()
    for index, product in enumerate(products, start=1):
        product.s_no = index
    context = {'products': products}
    return render(request, 'store/product_list.html', context)


# Add a new product
def add_product(request):
    if request.method == 'POST':
        name = request.POST['name']
        uom_id = request.POST['uom_id']
        price_per_unit = request.POST['price_per_unit']
        Product.objects.create(name=name, uom_id=uom_id, price_per_unit=price_per_unit)
        return redirect('product_list')
    return render(request, 'store/add_product.html')

# Delete a product
def delete_product(request, product_id):
    Product.objects.filter(id=product_id).delete()
    return redirect('product_list')
