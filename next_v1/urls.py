from django.urls import path
from next_v1.views import search_user, create_person

urlpatterns = [
    path("find-user/", search_user, name="find_user"),
    path("create-person/", create_person, name="create_person"),

]