from django.shortcuts import render
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from django.utils.dateparse import parse_date
from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer


class OrdersByDateRangeView(APIView):
    def get(self, request: Request) -> Response:
        start_date_str = request.query_params.get('start_date')
        embargo_date_str = request.query_params.get('embargo_date')
        if not (start_date_str and embargo_date_str):
            return Response({"error": "Both 'start_date' and 'embargo_date' are required (format: YYYY-MM-DD)"}, status=400)
        try:
            start_date = parse_date(start_date_str)
            embargo_date = parse_date(embargo_date_str)
            if not (start_date and embargo_date):
                return Response({"error": "Invalid date format. Use YYYY-MM-DD"}, status=400)
            queryset = Order.objects.filter(
                start_date__gte=start_date,
                embargo_date__lte=embargo_date
            )
            serializer = OrderSerializer(queryset, many=True)
            return Response(serializer.data, status=200)
        except ValueError:
            return Response({"error": "Invalid date format. Use YYYY-MM-DD"}, status=400)