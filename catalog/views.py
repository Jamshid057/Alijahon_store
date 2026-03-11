from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from catalog.models import Banner, Category, Product


def home_view(request):
    banners = Banner.objects.all()[:5]
    categories = Category.objects.all()
    best_selling = Product.objects.all()[:16]
    new_products = Product.objects.all()[:16]
    return render(
        request,
        "catalog/home.html",
        {
            "banners": banners,
            "categories": categories,
            "best_selling": best_selling,
            "new_products": new_products,
        },
    )


def shop_view(request, category_id=None):
    qs = Product.objects.select_related("category").prefetch_related("images")
    if category_id:
        qs = qs.filter(category_id=category_id)
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
    from django.core.paginator import Paginator
    paginator = Paginator(qs, 12)
    page = request.GET.get("page", 1)
    page_obj = paginator.get_page(page)
    categories = Category.objects.all()
    return render(
        request,
        "catalog/shop.html",
        {
            "page_obj": page_obj,
            "categories": categories,
            "current_category_id": category_id,
            "search_query": q,
        },
    )


def product_detail_view(request, pk):
    product = get_object_or_404(
        Product.objects.prefetch_related("images"),
        pk=pk,
    )
    return render(request, "catalog/product_detail.html", {"product": product})
