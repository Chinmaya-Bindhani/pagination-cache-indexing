from .serialiser import  ModelSerializer
from .. models import  Products
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

class See(ListCreateAPIView):
    serializer_class = ModelSerializer
    queryset = Products.objects.all()

class SeeAndDelete(RetrieveUpdateDestroyAPIView):
    serializer_class = ModelSerializer
    queryset = Products.objects.all()
