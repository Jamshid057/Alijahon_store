from django import forms
from django.contrib.auth import authenticate

from accounts.models import City, CustomUser, Region


class LoginForm(forms.Form):
    phone_number = forms.CharField(
        max_length=13,
        label="Telefon",
        widget=forms.TextInput(attrs={"placeholder": "+998901234567", "autocomplete": "tel"}),
    )
    password = forms.CharField(
        label="Parol",
        widget=forms.PasswordInput(attrs={"placeholder": "Parol", "autocomplete": "current-password"}),
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        super().__init__(*args, **kwargs)

    def clean(self):
        data = super().clean()
        phone = data.get("phone_number")
        password = data.get("password")
        if phone and password and self.request:
            user = authenticate(
                self.request,
                username=phone.strip(),
                password=password,
            )
            if user is None:
                raise forms.ValidationError("Telefon raqam yoki parol noto‘g‘ri.")
            if not user.is_active:
                raise forms.ValidationError("Bu hisob faol emas.")
            data["user"] = user
        return data


class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(
        label="Parol",
        widget=forms.PasswordInput(attrs={"placeholder": "Parol"}),
    )
    password2 = forms.CharField(
        label="Parolni takrorlash",
        widget=forms.PasswordInput(attrs={"placeholder": "Parolni takrorlang"}),
    )
    agreement = forms.BooleanField(
        label="Barcha shartlarga roziman",
        required=True,
        error_messages={"required": "Shartlarga rozilik bildirishingiz kerak."},
    )

    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "phone_number")
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "Ism"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Familiya"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "+998901234567"}),
        }
        labels = {
            "first_name": "Ism",
            "last_name": "Familiya",
            "phone_number": "Telefon",
        }

    def clean_phone_number(self):
        phone = self.cleaned_data.get("phone_number", "").strip()
        if CustomUser.objects.filter(phone_number=phone).exists():
            raise forms.ValidationError("Bu telefon raqam allaqachon ro‘yxatdan o‘tgan.")
        return phone

    def clean(self):
        data = super().clean()
        p1 = data.get("password1")
        p2 = data.get("password2")
        if p1 and p2 and p1 != p2:
            self.add_error("password2", "Parollar mos kelmadi.")
        return data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class ProfileSettingsForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "region", "city", "telegram_id", "bio")
        labels = {
            "first_name": "Ism",
            "last_name": "Familiya",
            "region": "Viloyat",
            "city": "Shahar/tuman",
            "telegram_id": "Telegram id raqami",
            "bio": "Foydalanuvchi haqida",
        }
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "settings-input"}),
            "last_name": forms.TextInput(attrs={"class": "settings-input"}),
            "region": forms.Select(attrs={"class": "settings-input settings-select"}),
            "city": forms.Select(attrs={"class": "settings-input settings-select"}),
            "telegram_id": forms.TextInput(attrs={"class": "settings-input", "placeholder": ""}),
            "bio": forms.Textarea(attrs={"class": "settings-input settings-textarea", "rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["region"].queryset = Region.objects.all().order_by("name")
        self.fields["city"].queryset = City.objects.none()
        if self.instance and self.instance.region_id:
            self.fields["city"].queryset = City.objects.filter(region=self.instance.region).order_by("name")

    def clean_telegram_id(self):
        val = self.cleaned_data.get("telegram_id")
        if val is None or val == "":
            return None
        try:
            val = int(val)
        except (TypeError, ValueError):
            raise forms.ValidationError("Raqam kiriting.")
        qs = CustomUser.objects.filter(telegram_id=val)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("Bu Telegram ID boshqa foydalanuvchi tomonidan ishlatilgan.")
        return val
