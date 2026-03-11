from django.urls import path

from accounts import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("contact/", views.contact_view, name="contact"),
    path("cabinet/", views.cabinet_view, name="cabinet"),
    path("cabinet/market/", views.cabinet_market_view, name="cabinet_market"),
    path("cabinet/orders/", views.cabinet_orders_view, name="cabinet_orders"),
    path("cabinet/links/", views.cabinet_links_view, name="cabinet_links"),
    path("cabinet/statistics/", views.cabinet_statistics_view, name="cabinet_statistics"),
    path("cabinet/contest/", views.cabinet_contest_view, name="cabinet_contest"),
    path("cabinet/payment/", views.cabinet_payment_view, name="cabinet_payment"),
    path("cabinet/settings/", views.cabinet_settings_view, name="cabinet_settings"),
    path("cabinet/favorites/", views.cabinet_favorites_view, name="cabinet_favorites"),
]
