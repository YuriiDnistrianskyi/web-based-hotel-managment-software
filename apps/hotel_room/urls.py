from django.urls import path

from apps.hotel_room.views.home_view import HomeView
from apps.hotel_room.views.room_create_view import RoomCreateView
from apps.hotel_room.views.room_update_view import RoomUpdateView

urlpatterns = [
    path('rooms/', HomeView.as_view(), name='home'),
    path('dashboard/rooms/create', RoomCreateView.as_view(), name='admin_room_create'),
    path('dashboard/rooms/edit/<int:pk>', RoomUpdateView.as_view(), name='admin_room_edit')
]