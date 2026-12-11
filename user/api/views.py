from rest_framework.response import Response

from .serialiser import  ModelSerializer
from .. models import  Products
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from django.core.cache import cache



class See(ListCreateAPIView):
    serializer_class = ModelSerializer
    queryset = Products.objects.all()
    def list(self,request,*args,**kwargs):
        cache_key = f"products:{request.get_full_path()}"
        cached_data = cache.get(cache_key)
        version = cache.get_or_set(PRODUCT_LIST_VERSION_KEY, 0, timeout=None)
        cache_key = f"products:v{version}:{request.get_full_path()}"

        if cached_data is not None:
            return Response(cached_data)

        response = super().list(request,*args,**kwargs)
        cache.set(cache_key,response.data,timeout=60)
        return  response

    def perform_create(self, serializer):
        serializer.save()
        invalidate_product_list_cache()

class SeeAndDelete(RetrieveUpdateDestroyAPIView):
    serializer_class = ModelSerializer
    queryset = Products.objects.all()

    def perform_update(self, serializer):
        serializer.save()
        invalidate_product_list_cache()

    def perform_destroy(self, instance):
        instance.delete()
        invalidate_product_list_cache()

PRODUCT_LIST_VERSION_KEY = "products:list:version"

def invalidate_product_list_cache():
    cache.add(PRODUCT_LIST_VERSION_KEY, 0, timeout=None)
    cache.incr(PRODUCT_LIST_VERSION_KEY)