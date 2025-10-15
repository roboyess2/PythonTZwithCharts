from django.urls import path

from . import views

urlpatterns = [
    path('',views.index_page , name = "index"),
    path('add/',views.add_payer , name = "addpayer"),
    path('visual/', views.visualization , name = "visual"),
    path('charts/', views.charts , name = "charts"),
    path('gistogramm/', views.gistogramm , name = "gistogramm")
]