from django.urls import path
from interview.order.views import OrderListCreateView, OrderTagListCreateView, TagOrdersListView


urlpatterns = [
    path("tags/", OrderTagListCreateView.as_view(), name="order-detail"),
    path("", OrderListCreateView.as_view(), name="order-list"),
    path("tag-orders-list/<int:id>", TagOrdersListView.as_view(), name="tag-orders-list")
]
