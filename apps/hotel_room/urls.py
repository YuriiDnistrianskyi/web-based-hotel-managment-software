from django.urls import path

from apps.hotel_room.views.home_view import HomeView
from apps.hotel_room.views.room_create_view import RoomCreateView
from apps.hotel_room.views.room_status_update_view import RoomStatusUpdateView
from apps.hotel_room.views.room_update_view import RoomUpdateView
from apps.hotel_room.views.rooms_view import RoomsView

urlpatterns = [
    path('rooms/', HomeView.as_view(), name='home'),
    path('dashboard/rooms/', RoomsView.as_view(), name='admin_rooms'),
    path('dashboard/rooms/create', RoomCreateView.as_view(), name='admin_room_create'),
    path('dashboard/rooms/<int:pk>/edit', RoomUpdateView.as_view(), name='admin_room_edit'),
    path('dashboard/rooms/<int:room_id>/status/edit/<str:status>', RoomStatusUpdateView.as_view(), name='admin_room_status_edit')
]