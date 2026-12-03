from django.urls import path
from django.views.i18n import set_language

from vorin_admin.views import account_settings_view, settings_hub_view

app_name = "vorin_admin"

urlpatterns = [
    path("language/", set_language, name="set_language"),
    path("workspace/", settings_hub_view, name="settings_hub"),
    path("profile/", account_settings_view, name="account_settings"),
]
