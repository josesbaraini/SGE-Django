from django.shortcuts import render
from .metrics import get_products_metrics, get_sales_metrics, get_daily_sales_data, get_daily_sales_quantity_data, get_graphic_product_category_metric, get_graphic_product_brand_metric
from django.contrib.auth.decorators import login_required
import json




@login_required(login_url='login')
def home(request):
    daily_sales_data = get_daily_sales_data()
    daily_sales_quantity_data = get_daily_sales_quantity_data()
    produt_count_by_category = get_graphic_product_category_metric()
    product_count_by_brand = get_graphic_product_brand_metric()

    context ={
        "products_metrics": get_products_metrics(),
        "sales_metrics": get_sales_metrics(),
        'daily_sales_data': json.dumps(daily_sales_data),
        'daily_sales_quantity_data': json.dumps(daily_sales_quantity_data),
        'product_count_by_category': json.dumps(produt_count_by_category),
        'product_count_by_brand': json.dumps(product_count_by_brand)
    

    }
    return render(request, 'home.html', context)