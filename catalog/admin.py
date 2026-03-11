from django.contrib import admin
from catalog.models import Banner, Category, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductModelAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]


@admin.register(Category)
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ("title",)


@admin.register(Banner)
class BannerModelAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "created_at")