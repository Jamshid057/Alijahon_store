from django.urls import path

from catalog import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("shop/", views.shop_view, name="shop"),
    path("shop/category/<int:category_id>/", views.shop_view, name="shop_category"),
    path("product/<int:pk>/", views.product_detail_view, name="product_detail"),
]
