from django.urls import path
from interview.order.views import OrderListCreateView, OrderTagListCreateView, OrderTagsListView


urlpatterns = [
    path("tags/", OrderTagListCreateView.as_view(), name="order-detail"),
    path("", OrderListCreateView.as_view(), name="order-list"),
    path('order-tags-list/<int:id>', OrderTagsListView.as_view(), name='order-tags-list')
]
