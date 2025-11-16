from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
import json


class Command(BaseCommand):
    help = "Load sample care home data for CareScope Intelligence"

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            type=str,
            default="fixtures/sample_data.json",
            help="Path to fixture file to load",
        )

    def handle(self, *args, **options):
        """Load sample data from fixture file."""
        fixture_file = options["file"]

        self.stdout.write(f"Loading sample data from {fixture_file}...")

        try:
            with open(fixture_file, "r") as f:
                data = json.load(f)

            with transaction.atomic():
                # Load regions
                for region_data in data:
                    if region_data["model"] == "locations.region":
                        from apps.locations.models import Region

                        region, created = Region.objects.update_or_create(
                            slug=region_data["fields"]["slug"],
                            defaults={
                                "name": region_data["fields"]["name"],
                                "description": region_data["fields"]["description"],
                                "order": region_data["pk"],
                            },
                        )
                        self.stdout.write(f"  Created/updated region: {region.name}")

                # Load counties
                for county_data in data:
                    if county_data["model"] == "locations.county":
                        from apps.locations.models import County

                        county, created = County.objects.update_or_create(
                            slug=county_data["fields"]["slug"],
                            defaults={
                                "name": county_data["fields"]["name"],
                                "region": Region.objects.get(
                                    slug=county_data["fields"]["region"]
                                ),
                            },
                        )
                        self.stdout.write(f"  Created/updated county: {county.name}")

                # Load towns
                for town_data in data:
                    if town_data["model"] == "locations.town":
                        from apps.locations.models import Town

                        town, created = Town.objects.update_or_create(
                            slug=town_data["fields"]["slug"],
                            defaults={
                                "name": town_data["fields"]["name"],
                                "counties": County.objects.get(
                                    slug=town_data["fields"]["counties"]
                                ),
                            },
                        )
                        self.stdout.write(f"  Created/updated town: {town.name}")

                # Load service types
                for service_data in data:
                    if service_data["model"] == "care_homes.serviceType":
                        from apps.care_homes.models import ServiceType

                        service_type, created = ServiceType.objects.update_or_create(
                            slug=service_data["fields"]["slug"],
                            defaults={
                                "name": service_data["fields"]["name"],
                                "description": service_data["fields"]["description"],
                            },
                        )
                        self.stdout.write(
                            f"  Created/updated service type: {service_type.name}"
                        )

                # Load care homes
                for home_data in data:
                    if home_data["model"] == "care_homes.carehome":
                        from apps.care_homes.models import CareHome, ServiceType

                        care_home, created = CareHome.objects.update_or_create(
                            slug=home_data["fields"]["slug"],
                            defaults={
                                "name": home_data["fields"]["name"],
                                "address": home_data["fields"]["address"],
                                "phone": home_data["fields"]["phone"],
                                "email": home_data["fields"]["email"],
                                "website": home_data["fields"]["website"],
                                "cqc_rating": home_data["fields"]["cqc_rating"],
                                "number_of_beds": home_data["fields"]["number_of_beds"],
                                "number_of_residents": home_data["fields"][
                                    "number_of_residents"
                                ],
                                "year_established": home_data["fields"][
                                    "year_established"
                                ],
                                "description": home_data["fields"]["description"],
                                "facilities": home_data["fields"]["facilities"],
                                "featured": home_data["fields"]["featured"],
                                "is_active": home_data["fields"]["is_active"],
                            },
                        )

                        # Add service types
                        if home_data["fields"]["service_types"]:
                            service_types = ServiceType.objects.filter(
                                slug__in=home_data["fields"]["service_types"]
                            )
                            care_home.service_types.set(service_types)

                        # Add town
                        if home_data["fields"]["town"]:
                            town = Town.objects.get(slug=home_data["fields"]["town"])
                            care_home.town = town

                        self.stdout.write(
                            f"  Created/updated care home: {care_home.name}"
                        )

            self.stdout.write(self.style.SUCCESS("Sample data loaded successfully!"))

        except FileNotFoundError:
            self.stdout.write(
                self.style.ERROR(f"Fixture file not found: {fixture_file}")
            )
        except json.JSONDecodeError:
            self.stdout.write(
                self.style.ERROR(f"Invalid JSON in fixture file: {fixture_file}")
            )
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error loading fixture: {str(e)}"))
