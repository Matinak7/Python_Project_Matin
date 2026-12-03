from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from carts.models import Cart, CartItem
from carts.serializers import CartSerializer, CartItemSerializer
from carts.services import add_to_cart, update_cart_item
from products.models import Products




















class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)

        cart = Cart.objects.prefetch_related(
            'items__product'
        ).get(id=cart.id)

        serializer = CartSerializer(cart)
        return Response(serializer.data)


class AddToCartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        product_id = request.data.get('product_id')

        try:
            quantity = int(request.data.get('quantity', 1))

            item = add_to_cart(
                request.user,
                product_id,
                quantity
            )

        except (TypeError, ValueError) as error:
            return Response(
                {'error': str(error) or 'Invalid quantity'},
                status=status.HTTP_400_BAD_REQUEST
            )

        except Products.DoesNotExist:
            return Response(
                {'error': 'Product not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {
                'message': 'Product added successfully',
                'item': CartItemSerializer(item).data
            },
            status=status.HTTP_201_CREATED
        )


class UpdateCartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, item_id):
        try:
            quantity = int(request.data.get('quantity'))

            item = update_cart_item(
                request.user,
                item_id,
                quantity
            )

        except (TypeError, ValueError) as error:
            return Response(
                {'error': str(error) or 'Invalid quantity'},
                status=status.HTTP_400_BAD_REQUEST
            )

        except CartItem.DoesNotExist:
            return Response(
                {'error': 'Cart item not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(
            {
                'message': 'Cart updated successfully',
                'item': CartItemSerializer(item).data
            }
        )


class RemoveCartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):
        cart = get_object_or_404(
            Cart,
            user=request.user
        )

        item = get_object_or_404(
            CartItem,
            id=item_id,
            cart=cart
        )

        item.delete()

        return Response(
            {'message': 'Product removed successfully'}
        )