def search_query(request):
    return {"search_query": request.GET.get("q", "")}


def header_categories(request):
    from catalog.models import Category
    return {"header_categories": Category.objects.all().order_by("title")}
