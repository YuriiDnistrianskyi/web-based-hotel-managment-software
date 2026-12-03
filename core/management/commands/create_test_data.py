from django.core.management.base import BaseCommand, CommandError

from core.create_test_data import create_funcs


class Command(BaseCommand):
    help = "Create sample users, hotel rooms, and bookings."

    def handle(self, *args, **options):
        for data_name, create_data in create_funcs.items():
            try:
                result = create_data()
            except Exception as error:
                raise CommandError(
                    f"Could not create test {data_name}: {error}"
                ) from error

            self.stdout.write(
                self.style.SUCCESS(
                    f"{data_name.capitalize()}: created {result['created']}; "
                    f"skipped {result['skipped']}."
                )
            )

        self.stdout.write(self.style.SUCCESS("Test data creation completed."))
