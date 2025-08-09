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


class OrderTagsListView(APIView):
    """List all tags associated with a specific order."""

    def get(self, request, id, *args, **kwargs) -> Response:
        """Retrieve tags for the order with the given ID."""
        try:
            order = Order.objects.get(id=id)
        except Order.DoesNotExist:
            return Response({"error": "Order Not Found"}, status=400)
        
        tags = order.tags.all()
        serializer = OrderTagSerializer(tags, many=True)
        return Response(serializer.data, status=200)