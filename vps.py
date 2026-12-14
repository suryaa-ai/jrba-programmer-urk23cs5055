
import argparse
import csv
import json
import os
import sys

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


def load_bookings(path):
    hub = Hub("Tiruchirappalli")
    rejected = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            next(reader, None)  # Skip header

            for row in reader:
                line_number = reader.line_num

                # Skip blank lines, but retain their line numbers
                if not row or all(not value.strip() for value in row):
                    continue

                row = [value.strip() for value in row]

                try:
                    if len(row) != 5:
                        raise ValueError(
                            f"expected 5 values, got {len(row)}"
                        )

                    parcel_id, sender, destination, weight, service = row

                    try:
                        weight_kg = float(weight)
                    except ValueError:
                        raise ValueError("weight must be a number")

                    parcel = make_parcel(
                        parcel_id,
                        sender,
                        destination,
                        weight_kg,
                        service
                    )

                    hub.add(parcel)

                except ValueError as error:
                    rejected.append({
                        "line": line_number,
                        "reason": str(error)
                    })

    except FileNotFoundError:
        raise

    return hub, rejected


def command_summary(args):
    hub, rejected = load_bookings(args.bookings)

    service_counts = {}

    for parcel in hub:
        service_counts[parcel.service] = (
            service_counts.get(parcel.service, 0) + 1
        )

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")

    services = ", ".join(
        f"{service}={service_counts[service]}"
        for service in sorted(service_counts)
    )

    print(f"By service: {services}")

    return 0


def command_export(args):
    hub, rejected = load_bookings(args.bookings)

    parcels = [parcel.to_dict() for parcel in hub]

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": parcels
    }

    output_folder = os.path.dirname(args.output)

    if output_folder:
        os.makedirs(output_folder, exist_ok=True)

    with open(args.output, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {args.output} ({len(parcels)} parcels)")

    return 0

def command_route(args):
    with open(args.roads, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        rows = []

        for row in reader:
            if not row or all(not value.strip() for value in row):
                continue

            if row[0].strip().lower() == "from":
                continue

            rows.append((
                row[0].strip(),
                row[1].strip(),
                float(row[2].strip())
            ))

    graph = build_graph(rows)

    distance, path = shortest_route(
        graph, args.start, args.end
    )

    if distance is None:
        print(f"No route from {args.start} to {args.end}")
    else:
        print(f"{' -> '.join(path)} ({distance} km)")

    return 0

def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Vaigai Parcel Service command-line tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")
    summary_parser.set_defaults(func=command_summary)

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument(
        "output",
        nargs="?",
        default="out/report.json"
    )
    export_parser.set_defaults(func=command_export)

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv"
    )
    route_parser.set_defaults(func=command_route)

    args = parser.parse_args(argv)

    try:
        return args.func(args)

    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1

    except ValueError as error:
        message = str(error)

        if message.startswith("Unknown town:"):
            print(f"Error: {message}", file=sys.stderr)
        else:
            print(f"Error: {message}", file=sys.stderr)

        return 1


if __name__ == "__main__":
    sys.exit(main())
