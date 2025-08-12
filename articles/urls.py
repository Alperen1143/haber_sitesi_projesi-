from django.urls import path
from .views import ArticListView
urlpatterns = [
    path('',ArticListView.as_view(),name="article_list"),
]
