from django.urls import path
from . import views

app_name = 'lotto'

urlpatterns = [
    path('buy/', views.buy_ticket, name='buy_ticket'),
    # 관리자 추첨 페이지 주소 추가!
    path('draw/', views.draw_view, name='draw_view'),
]