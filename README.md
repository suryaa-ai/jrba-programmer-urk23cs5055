# jrba-programmer-urk23cs5055
JRBA Software Programmer Practical Assessment

## Task 3 – CSV Booking Loader and CLI

The command-line application loads parcel bookings from a CSV file, validates records, generates booking summaries, exports reports as JSON, and calculates shortest delivery routes using the road network.

### Available Commands

| Command | Description | Exit Code |
|---|---|---|
| `python vps.py summary data/bookings.csv` | Displays valid bookings, rejected rows, total charges, and service counts. | 0 = Success, 1 = Error |
| `python vps.py export data/bookings.csv out/report.json` | Exports valid bookings and rejected records into a JSON report. | 0 = Success, 1 = Error |
| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest route and distance between two towns. | 0 = Success, 1 = Error |

### Features

- CSV loading and field validation.
- Rejection of invalid bookings with line numbers and reasons.
- Integration with the Task 2 parcel classes and Hub.
- Booking summary and JSON report generation.
- Shortest-route calculation using Dijkstra's algorithm.
- Error handling for missing files and unknown towns.