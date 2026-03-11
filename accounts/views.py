import json

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from accounts.forms import LoginForm, ProfileSettingsForm, RegisterForm
from accounts.models import City


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = LoginForm(request=request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.cleaned_data["user"])
        next_url = request.GET.get("next", "").strip() or "home"
        if next_url != "home" and not url_has_allowed_host_and_scheme(
            next_url, allowed_hosts=request.get_host(), require_https=request.is_secure()
        ):
            next_url = "home"
        return redirect(next_url)
    return render(request, "accounts/login.html", {"form": form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        phone = form.cleaned_data["phone_number"]
        password = form.cleaned_data["password1"]
        from django.contrib.auth import authenticate
        user = authenticate(request, username=phone, password=password)
        if user:
            login(request, user)
        return redirect("home")
    return render(request, "accounts/register.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("home")


def contact_view(request):
    return render(request, "accounts/contact.html")


@login_required
def cabinet_view(request):
    return render(request, "accounts/cabinet.html", {"cabinet_active": "cabinet"})


@login_required
def cabinet_section_view(request, section, title, description, action_url=None, action_text=None):
    return render(
        request,
        "accounts/cabinet_section.html",
        {
            "cabinet_active": section,
            "section_title": title,
            "section_description": description,
            "section_action_url": action_url,
            "section_action_text": action_text,
        },
    )


@login_required
def cabinet_market_view(request):
    from django.urls import reverse
    return cabinet_section_view(
        request,
        section="market",
        title="Market",
        description="Mahsulotlarni ko'rish va buyurtma berish.",
        action_url=reverse("shop"),
        action_text="Do'konga o'tish",
    )


@login_required
def cabinet_orders_view(request):
    return cabinet_section_view(
        request,
        section="orders",
        title="So'rovnomalar",
        description="Buyurtmalar ro'yxati. Hali buyurtmalar yo'q.",
    )


@login_required
def cabinet_links_view(request):
    return cabinet_section_view(
        request,
        section="links",
        title="Havolalar",
        description="Oqimlarni va havolalarni boshqarish.",
    )


@login_required
def cabinet_statistics_view(request):
    return cabinet_section_view(
        request,
        section="statistics",
        title="Statistika",
        description="Hisobotlar va tahlil.",
    )


@login_required
def cabinet_contest_view(request):
    return cabinet_section_view(
        request,
        section="contest",
        title="Konkurs",
        description="Konkurslarda ishtirok etish.",
    )


@login_required
def cabinet_payment_view(request):
    return cabinet_section_view(
        request,
        section="payment",
        title="To'lov",
        description="Balansdan pul yechish va to'lov usullari.",
    )


@login_required
def cabinet_settings_view(request):
    if request.method == "POST":
        form = ProfileSettingsForm(request.POST, instance=request.user)
        if request.POST.get("region"):
            form.fields["city"].queryset = City.objects.filter(region_id=request.POST["region"]).order_by("name")
        if form.is_valid():
            form.save()
            return redirect("accounts:cabinet_settings")
    else:
        form = ProfileSettingsForm(instance=request.user)
        region_id = request.GET.get("region") or request.user.region_id
        if region_id:
            form.fields["city"].queryset = City.objects.filter(region_id=region_id).order_by("name")
    cities_json = json.dumps(
        list(City.objects.order_by("region_id", "name").values("id", "name", "region_id"))
    )
    return render(
        request,
        "accounts/cabinet_settings.html",
        {"cabinet_active": "settings", "form": form, "cities_json": cities_json},
    )


@login_required
def cabinet_favorites_view(request):
    return cabinet_section_view(
        request,
        section="cabinet",
        title="Saralanganlar",
        description="Yoqtirgan mahsulotlaringiz ro'yxati. Hali saralanganlar yo'q.",
    )
