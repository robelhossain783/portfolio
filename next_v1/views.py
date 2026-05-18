from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["POST"])
def search_user(request):

    print(request.data)

    name = request.data.get("name")

    users = [
        {
            "id": 1,
            "name": "Rubel",
            "city": "Dhaka",
            "mobile_number": "01712345678",
            "nid_number": "1998123456789",
            "address": "Mirpur, Dhaka, Bangladesh",
            "email": "rubel@gmail.com"
        },

        {
            "id": 2,
            "name": "Karim",
            "city": "Khulna",
            "mobile_number": "01898765432",
            "nid_number": "1998765432101",
            "address": "Sonadanga, Khulna, Bangladesh",
            "email": "karim@gmail.com"
        },

        {
            "id": 3,
            "name": "Rahim",
            "city": "Rajshahi",
            "mobile_number": "01911223344",
            "nid_number": "1997555666777",
            "address": "Boalia, Rajshahi, Bangladesh",
            "email": "rahim@gmail.com"
        },
    ]

    result = []

    for user in users:

        if name.lower() in user["name"].lower():
            result.append(user)

    return Response({
        "success": True,
        "data": result
    })

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import PersonInfo

@api_view(["POST"])
def create_person(request):

    data = request.data

    user = PersonInfo.objects.create(
        name=data.get("name"),
        city=data.get("city"),
        mobile=data.get("mobile"),
        nid_number=data.get("nid_number"),
        address=data.get("address"),
        email=data.get("email"),
    )

    return Response({
        "success": True,
        "message": "User created successfully",
        "id": user.id
    })