# Device, Fog and Cloud Offloading

## Project Overview

This project implements a Device, Fog and Cloud Offloading system that evaluates different computing layers and selects a suitable processing layer based on task latency, energy consumption, deadlines, and privacy requirements.

The system uses a simulation model and Docker-based services to demonstrate intelligent task allocation.

## Objectives

- Distribute computational tasks across Device, Fog, and Cloud layers.
- Reduce energy consumption.
- Improve task response time.
- Meet task deadlines.
- Prevent privacy-sensitive tasks from being processed by the Cloud.

## Technologies Used

- Python
- Flask
- HTML and CSS
- JavaScript
- Docker
- Docker Compose
- Pytest

## System Architecture

The project consists of four Docker services:

1. **Dashboard:** Provides the web interface and communicates with processing services.
2. **Device Service:** Processes tasks locally.
3. **Fog Service:** Simulates nearby edge processing.
4. **Cloud Service:** Simulates remote cloud processing.

## Main Features

- Performance simulation of 500 tasks.
- Task distribution across Device and Fog nodes.
- Latency and energy comparisons.
- Deadline-based task selection.
- Privacy-aware offloading.
- Live task offloading through Docker services.
- Web-based performance dashboard.

## Offloading Mechanism

The system evaluates the estimated latency and energy consumption of available processing layers.

When privacy is enabled, Cloud processing is excluded.

If suitable processing options meet the task deadline, the system selects the option with the lowest combined latency and energy score:

`Score = Latency + (Energy × 3)`

If no option meets the deadline, the system selects the available option with the lowest latency.

## Running the Project

Start the Docker services:

```bash
docker compose up --build -d
```

Open the Codespaces forwarded port **5000** to access the dashboard.

To stop the services:

```bash
docker compose down
```

## Performance Results

The 500-task simulation produced the following results:

| Metric | Result |
|---|---:|
| Total Tasks | 500 |
| Deadline Success | 100% |
| Energy Saving | 62.43% |
| Average Energy | 1.88 |
| Fog Peak Utilization | 78.45% |

Task distribution:

| Processing Layer | Tasks |
|---|---:|
| Device | 400 |
| Fog 1 | 30 |
| Fog 2 | 11 |
| Fog 3 | 59 |
| Cloud | 0 |

## Limitations

- Performance values are mathematical simulation estimates, not real hardware measurements.
- The Docker services use simplified processing models.
- Fog service utilization and bandwidth are currently fixed in the service implementation.
- Results may vary when simulation parameters change.

## Conclusion

The project demonstrates an intelligent task offloading approach across Device, Fog, and Cloud computing layers. It combines performance simulation, privacy-aware decision-making, and Docker-based processing services through a web dashboard.