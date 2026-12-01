from django.urls import path

from home.views import ProductsInCategorys , Serch , ShowCategorys

urlpatterns = [

    path('search/' , Serch.as_view()),

    path('show-category/' , ShowCategorys.as_view()),

    path('products-in-category/<int:category_id>/' , ProductsInCategorys.as_view()),

]