"""Backend module for SAHU – Smart Services.

Preserves and modularizes the original SAHU Python booking, price calculator,
CSV persistence, cancellation, and statistics logic from SAHU_Project.ipynb so
both the Streamlit web application and CLI workflows share one source of truth.
"""

from __future__ import annotations

import csv
import os
from pathlib import Path
from typing import Any
from mascot import render_sahu_mascot
PROJECT_ROOT = Path(__file__).resolve().parent
BOOKINGS_CSV_PATH = PROJECT_ROOT / "bookings.csv"

ADDITIONAL_FEE = 200

FIELDNAMES = [
    "customer_name",
    "customer_area",
    "service",
    "base_price",
    "additional_fee",
    "total_price",
]

# Original SAHU services catalog preserved exactly from SAHU_Project.ipynb
services: dict[int, dict[str, Any]] = {
    1: {"name": "Home Cleaning", "price": 2000},
    2: {"name": "Plumbing", "price": 1500},
    3: {"name": "Electrician", "price": 1800},
    4: {"name": "AC Repair", "price": 2500},
    5: {"name": "Painting", "price": 3000},
}

# Presentation metadata paired by service ID (kept separate from `services`)
SERVICE_METADATA: dict[int, dict[str, str]] = {
    1: {
        "category": "Home Care",
        "tagline": "Sparkling rooms from floor to ceiling",
        "description": (
            "Deep dusting, kitchen & bath sanitization, and tidy room refresh "
            "by trained SAHU cleaning specialists."
        ),
        "duration": "2 - 3 hrs",
        "badge": "Most Loved",
        "accent": "#06B6D4",
        "gradient": "linear-gradient(135deg, #22D3EE 0%, #3B82F6 100%)",
        "icon": "cleaning_services",
        "asset": "cleaning.svg",
    },
    2: {
        "category": "Repairs",
        "tagline": "Zero leaks, happy pipes",
        "description": (
            "Fast leak detection, tap & sink replacement, drain unclogging, "
            "and bathroom fitting repairs."
        ),
        "duration": "1 - 2 hrs",
        "badge": "Quick Fix",
        "accent": "#3B82F6",
        "gradient": "linear-gradient(135deg, #60A5FA 0%, #7C3AED 100%)",
        "icon": "plumbing",
        "asset": "plumbing.svg",
    },
    3: {
        "category": "Electrical",
        "tagline": "Safe wiring and bright spaces",
        "description": (
            "Switchboard repairs, fan & light installation, breaker checks, "
            "and certified home electrical troubleshooting."
        ),
        "duration": "1 - 2 hrs",
        "badge": "Safety First",
        "accent": "#F59E0B",
        "gradient": "linear-gradient(135deg, #FBBF24 0%, #F97316 100%)",
        "icon": "electrical_services",
        "asset": "electrician.svg",
    },
    4: {
        "category": "Cooling",
        "tagline": "Breezy cooling all season long",
        "description": (
            "Complete AC servicing, coil wash, gas pressure check, filter clean, "
            "and cooling performance tune-up."
        ),
        "duration": "1.5 - 2.5 hrs",
        "badge": "Top Rated",
        "accent": "#EC4899",
        "gradient": "linear-gradient(135deg, #F472B6 0%, #8B5CF6 100%)",
        "icon": "ac_unit",
        "asset": "ac_repair.svg",
    },
    5: {
        "category": "Makeover",
        "tagline": "Fresh vibrant walls with zero mess",
        "description": (
            "Smooth wall priming, vibrant color coats, touch-up finishing, "
            "and furniture protection for any room."
        ),
        "duration": "4 - 6 hrs",
        "badge": "Studio Finish",
        "accent": "#F97316",
        "gradient": "linear-gradient(135deg, #FB923C 0%, #EC4899 100%)",
        "icon": "format_paint",
        "asset": "painting.svg",
    },
}


def get_service_id_by_name(service_name: str) -> int | None:
    """Return the service ID matching a service name, or None if not found."""
    for service_id, details in services.items():
        if details["name"] == service_name:
            return service_id
    return None


def validate_customer_details(
    customer_name: str,
    customer_area: str,
) -> tuple[bool, str, str, str]:
    """Validate and clean customer name and area inputs.

    Mirrors the validation rules of the original `get_customer_details()`.
    Returns `(is_valid, clean_name, clean_area, error_message)`.
    """
    clean_name = (customer_name or "").strip()
    clean_area = (customer_area or "").strip()

    if not clean_name:
        return False, clean_name, clean_area, "Error: Name cannot be empty!"
    if not clean_area:
        return False, clean_name, clean_area, "Error: Area cannot be empty!"
    return True, clean_name, clean_area, ""


def calculate_price(service_choice: int) -> dict[str, Any]:
    """Compute base price, additional fee, and total price for a service ID."""
    if service_choice not in services:
        raise ValueError(f"Invalid service selection: {service_choice}")

    selected_service = services[service_choice]
    service_name = str(selected_service["name"])
    base_price = int(selected_service["price"])
    additional_fee = ADDITIONAL_FEE
    total_price = base_price + additional_fee

    return {
        "service_choice": service_choice,
        "service": service_name,
        "base_price": base_price,
        "additional_fee": additional_fee,
        "total_price": total_price,
    }


def build_booking_record(
    customer_name: str,
    customer_area: str,
    service_choice: int,
) -> dict[str, Any]:
    """Build a validated booking record dictionary matching the CSV schema."""
    is_valid, clean_name, clean_area, error_msg = validate_customer_details(
        customer_name, customer_area
    )
    if not is_valid:
        raise ValueError(error_msg)

    price_info = calculate_price(service_choice)
    return {
        "customer_name": clean_name,
        "customer_area": clean_area,
        "service": price_info["service"],
        "base_price": price_info["base_price"],
        "additional_fee": price_info["additional_fee"],
        "total_price": price_info["total_price"],
    }


def ensure_bookings_csv(csv_path: Path | str = BOOKINGS_CSV_PATH) -> Path:
    """Ensure the bookings CSV exists with the standard header row."""
    path = Path(csv_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or os.path.getsize(path) == 0:
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
    return path


def save_booking(
    booking: dict[str, Any],
    csv_path: Path | str = BOOKINGS_CSV_PATH,
) -> bool:
    """Append a single booking dictionary to bookings.csv.

    Preserves the original `save_booking(booking)` behavior while returning
    True on verified write or False if validation/IO fails.
    """
    try:
        for field in FIELDNAMES:
            if field not in booking:
                return False

        path = Path(csv_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        file_exists = path.exists()

        with path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            if not file_exists or os.path.getsize(path) == 0:
                writer.writeheader()
            writer.writerow({field: booking[field] for field in FIELDNAMES})
        return True
    except OSError:
        return False


def load_bookings(csv_path: Path | str = BOOKINGS_CSV_PATH) -> list[dict[str, Any]]:
    """Read all saved booking records from bookings.csv with typed prices."""
    path = Path(csv_path)
    if not path.exists() or os.path.getsize(path) == 0:
        return []

    records: list[dict[str, Any]] = []
    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if not row or not row.get("customer_name"):
                continue
            records.append(
                {
                    "customer_name": str(row.get("customer_name", "")).strip(),
                    "customer_area": str(row.get("customer_area", "")).strip(),
                    "service": str(row.get("service", "")).strip(),
                    "base_price": int(row.get("base_price", 0)),
                    "additional_fee": int(row.get("additional_fee", ADDITIONAL_FEE)),
                    "total_price": int(row.get("total_price", 0)),
                }
            )
    return records


def cancel_booking(
    booking_number: int,
    csv_path: Path | str = BOOKINGS_CSV_PATH,
) -> tuple[bool, dict[str, Any] | str]:
    """Cancel a booking by 1-based booking number and rewrite bookings.csv.

    Mirrors the original `cancel_booking()` logic cleanly for web & CLI reuse.
    """
    path = Path(csv_path)
    if not path.exists():
        return False, "No bookings found!"

    all_bookings = load_bookings(path)
    if not all_bookings:
        return False, "No bookings available!"

    if not (1 <= booking_number <= len(all_bookings)):
        return False, "Invalid booking number!"

    cancelled = all_bookings.pop(booking_number - 1)

    try:
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(all_bookings)
        return True, cancelled
    except OSError as exc:
        return False, f"Failed to update bookings file: {exc}"


def booking_statistics(csv_path: Path | str = BOOKINGS_CSV_PATH) -> dict[str, Any]:
    """Compute aggregate statistics from bookings.csv.

    Mirrors the original `booking_statistics()` calculations:
    total bookings, total revenue, per-service counts, and popular service.
    """
    records = load_bookings(csv_path)
    if not records:
        return {
            "total_bookings": 0,
            "total_revenue": 0,
            "popular_service": None,
            "service_counts": {},
            "service_revenue": {},
            "average_price": 0,
        }

    total_bookings = len(records)
    total_revenue = sum(int(record["total_price"]) for record in records)

    service_counts: dict[str, int] = {}
    service_revenue: dict[str, int] = {}
    for record in records:
        service_name = record["service"]
        service_counts[service_name] = service_counts.get(service_name, 0) + 1
        service_revenue[service_name] = service_revenue.get(service_name, 0) + int(
            record["total_price"]
        )

    popular_service = max(service_counts, key=lambda name: service_counts[name])
    average_price = round(total_revenue / total_bookings)

    return {
        "total_bookings": total_bookings,
        "total_revenue": total_revenue,
        "popular_service": popular_service,
        "service_counts": service_counts,
        "service_revenue": service_revenue,
        "average_price": average_price,
    }


# --- Optional CLI entry point preserving the original terminal experience ---

def get_customer_details() -> tuple[str, str]:
    """Prompt for validated customer name and area in CLI mode."""
    while True:
        customer_name = input("Enter your name: ").strip()
        if customer_name:
            break
        print("Error: Name cannot be empty!")

    while True:
        customer_area = input("Enter your area: ").strip()
        if customer_area:
            break
        print("Error: Area cannot be empty!")

    return customer_name, customer_area


def get_service_choice() -> int:
    """Prompt for a valid service number (1-5) in CLI mode."""
    while True:
        try:
            service_choice = int(input("Enter service number: "))
            if service_choice in services:
                return service_choice
            print("Error: Please select a valid service!")
        except ValueError:
            print("Error: Please enter numbers only!")


def show_booking_history() -> None:
    """Print saved bookings in CLI mode."""
    print("\n===== SAHU BOOKING HISTORY =====")
    records = load_bookings()
    if not records:
        print("No bookings found!")
        return
    for number, record in enumerate(records, start=1):
        print("\nBooking Number:", number)
        print("Customer:", record["customer_name"])
        print("Area:", record["customer_area"])
        print("Service:", record["service"])
        print("Total Price: Rs.", record["total_price"])


def main_menu() -> None:
    """Run the original SAHU Smart Services terminal menu."""
    while True:
        print("\n================================")
        print("       SAHU SMART SERVICES")
        print("================================")
        print("1. Book a Service")
        print("2. View Booking History")
        print("3. Cancel Booking")
        print("4. Booking Statistics")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            customer_name, customer_area = get_customer_details()
            print("\nAvailable Services:")
            for number, service in services.items():
                print(number, service["name"], "- Rs.", service["price"])
            service_choice = get_service_choice()
            booking = build_booking_record(customer_name, customer_area, service_choice)
            if save_booking(booking):
                print("Booking saved successfully!")
                print("\nTotal Price: Rs.", booking["total_price"])
            else:
                print("Error: Failed to save booking.")
        elif choice == "2":
            show_booking_history()
        elif choice == "3":
            records = load_bookings()
            if not records:
                print("No bookings available!")
                continue
            print("\n===== CANCEL BOOKING =====")
            for number, record in enumerate(records, start=1):
                print(number, record["customer_name"], "-", record["service"])
            try:
                booking_number = int(input("\nEnter booking number to cancel: "))
                ok, result = cancel_booking(booking_number)
                if ok and isinstance(result, dict):
                    print("\nBooking cancelled successfully!")
                    print("Cancelled Customer:", result["customer_name"])
                else:
                    print(result)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "4":
            stats = booking_statistics()
            if stats["total_bookings"] == 0:
                print("No bookings available!")
                continue
            print("\n===== SAHU STATISTICS DASHBOARD =====")
            print("Total Bookings:", stats["total_bookings"])
            print("Total Revenue: Rs.", stats["total_revenue"])
            print("Most Popular Service:", stats["popular_service"])
            print("\n===== SERVICE REPORT =====")
            for service_name, count in stats["service_counts"].items():
                print(service_name, ":", count, "Bookings")
        elif choice == "5":
            print("\nThank you for using SAHU!")
            break
        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
