from django.shortcuts import render
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer


class DeactivateOrderView(APIView):
    def post(self, request: Request, id: int) -> Response:
        try:
            order = Order.objects.get(id=id)
            order.is_active = False
            order.save()
            return Response({"message": f"Order {id} deactivated"}, status=200)
        except Order.DoesNotExist:
            return Response({"error": f"Order with id {id} not found"}, status=404)
