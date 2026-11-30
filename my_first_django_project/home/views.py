from rest_framework.views import APIView

from rest_framework import status

from rest_framework.response import Response

from home.services import serch , show_category , get_product_by_category

class ShowCategorys(APIView):

    def get(self , request):

        categorys = show_category()

        return Response(categorys , status=status.HTTP_200_OK)

class Serch(APIView):

    def post(self , request):

        product_name = request.query_params.get('product_name')

        if not product_name:

            return Response({'eror' : 'product not found'} , status=status.HTTP_400_BAD_REQUEST)

        product = serch(product_name=product_name)

        return Response({'data' : product} , status=status.HTTP_200_OK)

class ProductsInCategorys(APIView):

    def post(self , request):

        category_id = request.query_params.get('category_id')

        if not category_id:

            return Response({'eror' : 'invalid category id'} , status=status.HTTP_400_BAD_REQUEST)

        category = get_product_by_category(category_id=category_id)

        return Response({'data' : category} , status=status.HTTP_200_OK)