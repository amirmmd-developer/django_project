from products.models import Products , Category

def show_category():

    category_items = []

    categorys = Category.objects.all()

    for i in categorys:

        category_items.append({'id' : i.id , 'name' : i.name})

    return category_items

def serch(product_name):

    product = Products.objects.filter(name__icontains=product_name)

    return product

def get_product_by_category(category_id):

    category = Products.objects.filter(category_id=category_id)

    return category