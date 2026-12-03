from django.db import transaction
from carts.models import Cart, CartItem
from products.models import Products














@transaction.atomic
def add_to_cart(user, product_id, quantity):
    product = Products.objects.select_for_update().get(id=product_id)

    if quantity < 1:
        raise ValueError('Quantity must be greater than zero')

    cart, _ = Cart.objects.get_or_create(user=user)

    cart_item, _ = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 0}
    )

    new_quantity = cart_item.quantity + quantity

    if new_quantity > product.count:
        raise ValueError('Not enough product stock')

    cart_item.quantity = new_quantity
    cart_item.save()

    return cart_item


@transaction.atomic
def update_cart_item(user, item_id, quantity):
    if quantity < 1:
        raise ValueError('Quantity must be greater than zero')

    item = CartItem.objects.select_related('product').get(
        id=item_id,
        cart__user=user
    )

    if quantity > item.product.count:
        raise ValueError('Not enough product stock')

    item.quantity = quantity
    item.save()

    return item