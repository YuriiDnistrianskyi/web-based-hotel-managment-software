from apps.hotel_room.constants import ConstRoomStatus, ConstRoomType
from apps.hotel_room.repositories import room_type_rep
from apps.hotel_room.services import hotel_room_service

ROOM_DATA = [
    {"number": "101", "capacity": 1, "price": 1200, "type_title": ConstRoomType.STANDARD},
    {"number": "102", "capacity": 2, "price": 1600, "type_title": ConstRoomType.STANDARD},
    {"number": "103", "capacity": 2, "price": 1700, "type_title": ConstRoomType.STANDARD},
    {"number": "201", "capacity": 2, "price": 2200, "type_title": ConstRoomType.ECONOMY},
    {"number": "202", "capacity": 3, "price": 2600, "type_title": ConstRoomType.ECONOMY},
    {"number": "203", "capacity": 3, "price": 2800, "type_title": ConstRoomType.ECONOMY},
    {"number": "301", "capacity": 2, "price": 3200, "type_title": ConstRoomType.DELUXE},
    {"number": "302", "capacity": 4, "price": 3800, "type_title": ConstRoomType.DELUXE},
    {"number": "303", "capacity": 4, "price": 4000, "type_title": ConstRoomType.DELUXE},
]


def create_test_rooms():
    """Create sample rooms and return created/skipped counts."""
    created_count = 0
    skipped_count = 0

    for room in ROOM_DATA:
        existing_rooms = hotel_room_service.get(
            number__icontains=room['number']
        ).filter(number=room['number'])
        if existing_rooms.exists():
            skipped_count += 1
            continue

        room_type = room_type_rep.get_by_title(room['type_title'])
        if not room_type:
            skipped_count += 1
            continue

        hotel_room_service.create(
            number=room['number'],
            discription=f"Test hotel room {room['number']}.",
            image=None,
            capacity=room["capacity"],
            price=room["price"],
            type=room_type,
            status=ConstRoomStatus.VACANT,
        )
        created_count += 1

    return {"created": created_count, "skipped": skipped_count}
