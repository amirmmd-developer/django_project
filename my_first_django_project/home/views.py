from rest_framework.views import APIView

from rest_framework import status

from rest_framework.response import Response

from home.services import serch , show_category , get_product_by_category

from home.serializers import HomeCategorySerializer , HomeProductSerializer

class ShowCategorys(APIView):

    def get(self , request):

        categorys = show_category()

        serializer = HomeCategorySerializer(categorys , many = True)

        return Response(serializer.data , status=status.HTTP_200_OK)

class Serch(APIView):

    def get(self , request):

        product_name = request.query_params.get('product_name')

        if not product_name:

            return Response({'eror' : 'product not found'} , status=status.HTTP_400_BAD_REQUEST)

        product = serch(product_name=product_name)

        serializer = HomeProductSerializer(product , many = True)

        return Response({'data' : serializer.data} , status=status.HTTP_200_OK)

class ProductsInCategorys(APIView):

    def get(self , request , category_id):

        category = get_product_by_category(category_id=category_id)

        serializer = HomeProductSerializer(category , many = True)

        return Response({'data' : serializer.data} , status=status.HTTP_200_OK)