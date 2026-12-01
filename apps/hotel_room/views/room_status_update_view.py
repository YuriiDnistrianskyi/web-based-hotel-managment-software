from django.http import Http404
from django.shortcuts import redirect
from django.views.generic import View

from apps.hotel_room.constants import ConstRoomStatus
from apps.hotel_room.services import hotel_room_service
from apps.user.mixins import AdminRequiredMixin


class RoomStatusUpdateView(AdminRequiredMixin, View):
    statuses = {
        ConstRoomStatus.VACANT: hotel_room_service.make_vacant,
        ConstRoomStatus.OCCUPIED: hotel_room_service.make_occupied,
        ConstRoomStatus.UNAVAILABLE: hotel_room_service.make_unavailable 
    }

    def post(self, request, room_id: int, status: str):
        func = self.statuses.get(status)
        if not func:
            return Http404
        
        func(room_id)
        return redirect(request.META.get('HTTP_REFERER', 'admin_rooms'))
