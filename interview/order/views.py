from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.views import APIView
from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer


class TagOrdersListView(APIView):
    """List all orders associated with a specific tag."""

    def get(self, request, id, *args, **kwargs) -> Response:
        """Retrieve orders for the tag with the given ID."""
        try:
            tag = OrderTag.objects.get(id=id)
        except OrderTag.DoesNotExist:
            return Response({"error": "Tag not found"}, status=404)
        
        orders = tag.orders.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=200)
