# SafeTrak: College Bus Tracking System

A real-time bus tracking and booking system designed for college transportation management. The project provides a Flask-based REST API backend and a clean web-based frontend interface.

## Features

- **Real-Time Tracking**: Get live bus coordinates, speeds, and ETA updates.
- **Seat Booking**: Book available seats in real-time.
- **Fleet Summary**: Monitor operational metrics, average speeds, active/delayed counts, and seating statistics.
- **Routes Overview**: Check bus routes, statuses, and assign buses.
- **Responsive Web Dashboard**: A visual web interface serving statistics and maps.

## Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, Vanilla JavaScript, CSS3

## Getting Started

### Prerequisites

- Python 3.10+
- `pip` (Python package manager)

### Installation & Run

1. **Clone the repository**:
   ```bash
   git clone <your-repository-url>
   cd college-bus-tracker
   ```

2. **Set up virtual environment & install dependencies**:
   ```bash
   # Create a virtual environment
   python -m venv .venv
   
   # Activate virtual environment
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate

   # Install dependencies
   pip install -r backend/requirements.txt
   ```

3. **Start the backend server**:
   ```bash
   python backend/app.py
   ```
   The application will serve the API and the static frontend.
   - Open your browser and navigate to: [http://localhost:5000](http://localhost:5000)

## API Endpoints

- `GET /api/dashboard` - Get full dashboard details (buses, fleet status, metrics).
- `GET /api/buses` - List all buses.
- `GET /api/bus/<bus_id>` - Get details of a specific bus.
- `GET /api/bus/<bus_id>/track` - Track specific bus location and speed.
- `POST /api/bus/<bus_id>/book` - Book a seat on a bus.
- `GET /api/fleet/status` - Summary of active buses and seats.
- `GET /api/routes` - List of routes and active buses.
