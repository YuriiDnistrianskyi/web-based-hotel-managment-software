from datetime import date

from apps.user.services import user_service

TEST_USERS = [
    {
        "first_name": "John",
        "last_name": "Smith",
        "email": "test@test1.com",
        "phone": "+380501000001",
        "date_of_birth": date(1998, 4, 12),
        "password": "1111",
        "role": "User",
    },
    {
        "first_name": "Emily",
        "last_name": "Johnson",
        "email": "test@test2.com",
        "phone": "+380501000002",
        "date_of_birth": date(2000, 8, 25),
        "password": "1111",
        "role": "User",
    },
    {
        "first_name": "Michael",
        "last_name": "Brown",
        "email": "test@test3.com",
        "phone": "+380501000003",
        "date_of_birth": date(1995, 1, 7),
        "password": "1111",
        "role": "User",
    },
    {
        "first_name": "Sophia",
        "last_name": "Wilson",
        "email": "test@test4.com",
        "phone": "+380501000004",
        "date_of_birth": date(2001, 11, 19),
        "password": "1111",
        "role": "User",
    },
    {
        "first_name": "Daniel",
        "last_name": "Taylor",
        "email": "test@test5.com",
        "phone": "+380501000005",
        "date_of_birth": date(1997, 6, 3),
        "password": "1111",
        "role": "User",
    },
]


def create_test_users():
    """Create sample users and return created/skipped counts."""
    created_count = 0
    skipped_count = 0

    for user_data in TEST_USERS:
        try:
            user_service.create(**user_data)
        except ValueError:
            # UserService raises ValueError when email or phone already exists.
            skipped_count += 1
            continue

        created_count += 1

    return {"created": created_count, "skipped": skipped_count}
