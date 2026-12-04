from django.urls import path
from .import views

urlpatterns=[

        path("Process_order/",views.Process_order,name='Process_order'),
        path('complete_order/<int:order_id>/',views.complete_order,name='complete_order'),
        path('order_history/', views.order_history, name='order_history'),
        path('track_order/<int:order_id>/',views.track_order,name='track_order'),
        

]