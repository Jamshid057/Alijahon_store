from django.db import models

from common.models import BaseModel


class Category(models.Model):
    title = models.CharField(max_length=255, unique=True)
    image = models.ImageField(upload_to="categories/", blank=True, null=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ["title"]

    def __str__(self):
        return self.title


class Banner(BaseModel):
    title = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to="banners/")
    link = models.URLField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = "Banner"
        verbose_name_plural = "Banners"
        ordering = ["order"]

    def __str__(self):
        return self.title or f"Banner {self.pk}"


class Product(BaseModel):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=0)
    quantity = models.SmallIntegerField(default=0)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    def get_main_image(self):
        img = self.images.filter(is_main=True).first()
        return img or self.images.first()


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/")
    is_main = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Product image"
        verbose_name_plural = "Product images"

    def __str__(self):
        return f"{self.product.name} — image"

    def save(self, *args, **kwargs):
        if self.is_main and self.product_id:
            ProductImage.objects.filter(product=self.product, is_main=True).update(
                is_main=False
            )
        super().save(*args, **kwargs)