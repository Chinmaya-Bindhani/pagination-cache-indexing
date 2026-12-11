from django.urls import path
from . views import See,SeeAndDelete

urlpatterns=[
    path('', See.as_view(), name="product-list"),
    path('<int:pk>/', SeeAndDelete.as_view(), name="product-detail")
]