from django.db import transaction

from carts.models import Cart
from orders.models import Order, OrderItem
from products.models import Products


@transaction.atomic
def create_order(user):
    cart = Cart.objects.select_for_update().get(user=user)

    cart_items = list(
        cart.items.select_related('product').all()
    )

    if not cart_items:
        raise ValueError('Your cart is empty')

    order_items_data = []
    total_price = 0

    for cart_item in cart_items:
        if cart_item.quantity < 1:
            raise ValueError('Invalid product quantity')

        product = Products.objects.select_for_update().filter(
            id=cart_item.product_id
        ).first()

        if product is None:
            raise ValueError('Product not found')

        if product.count < cart_item.quantity:
            raise ValueError(
                f'Not enough stock for {product.name}'
            )

        item_total_price = product.price * cart_item.quantity
        total_price += item_total_price

        order_items_data.append(
            {
                'product': product,
                'product_name': product.name,
                'price': product.price,
                'quantity': cart_item.quantity
            }
        )

    order = Order.objects.create(
        user=user,
        total_price=total_price,
        status='pending'
    )

    for item_data in order_items_data:
        product = item_data['product']

        OrderItem.objects.create(
            order=order,
            product=product,
            product_name=item_data['product_name'],
            price=item_data['price'],
            quantity=item_data['quantity']
        )

        product.count -= item_data['quantity']
        product.save(update_fields=['count'])

    cart.items.all().delete()

    return order


@transaction.atomic
def cancel_order(user, order_id):
    order = Order.objects.select_for_update().get(
        id=order_id,
        user=user
    )

    if order.status not in ['pending', 'processing']:
        raise ValueError('This order cannot be cancelled')

    order_items = order.items.select_related('product').all()

    for item in order_items:
        if item.product is not None:
            product = Products.objects.select_for_update().get(
                id=item.product.id
            )

            product.count += item.quantity
            product.save(update_fields=['count'])

    order.status = 'cancelled'
    order.save(update_fields=['status'])

    return order