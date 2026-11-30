from django.urls import path

from home.views import ProductsInCategorys , Serch , ShowCategorys

urlpatterns = [

    path('serch/' , Serch.as_view()),

    path('show_category/' , ShowCategorys.as_view()),

    path('products_in_category/' , ProductsInCategorys.as_view()),

]