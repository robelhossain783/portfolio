from django.contrib import admin
from .models import PersonInfo

@admin.register(PersonInfo)
class PersonInfoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "city",
        "mobile",
        "nid_number",
        "email",
    )

    search_fields = ("name", "mobile", "nid_number", "email")

    list_filter = ("city",)