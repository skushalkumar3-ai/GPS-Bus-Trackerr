from flask import Flask, jsonify, request, send_from_directory
import time
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='')

# ==================== SERVE FRONTEND ====================
@app.route('/')
def serve_frontend():
    return send_from_directory('../frontend', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('../frontend', path)

# ==================== REAL BUS DATA ====================
buses = {
    "BUS001": {
        "id": "BUS001",
        "name": "Bus 124",
        "route": "Hawk Route",
        "latitude": 15.3975,
        "longitude": 75.8890,
        "status": "on_route",
        "speed": 35,
        "eta_minutes": 5,
        "next_stop": "Main Gate",
        "timing": "09:00 AM - 05:00 PM",
        "seats_available": 15,
        "seats_total": 40,
        "driver_name": "Rajesh Kumar",
        "driver_rating": 4.5,
        "last_stop": "Elm Street Elm.",
        "status_text": "On Route"
    },
    "BUS002": {
        "id": "BUS002",
        "name": "Bus 088",
        "route": "Downtown Route",
        "latitude": 15.3970,
        "longitude": 75.8895,
        "status": "on_route",
        "speed": 25,
        "eta_minutes": 10,
        "next_stop": "Canteen",
        "timing": "08:30 AM - 06:00 PM",
        "seats_available": 8,
        "seats_total": 40,
        "driver_name": "Suresh Singh",
        "driver_rating": 4.2,
        "last_stop": "Elm Street Elm.",
        "status_text": "On Route"
    },
    "BUS003": {
        "id": "BUS003",
        "name": "Bus 210",
        "route": "Express Route",
        "latitude": 15.3980,
        "longitude": 75.8885,
        "status": "arrived",
        "speed": 0,
        "eta_minutes": 0,
        "next_stop": "North Terminal",
        "timing": "09:30 AM - 04:30 PM",
        "seats_available": 25,
        "seats_total": 40,
        "driver_name": "Vikram Patel",
        "driver_rating": 4.8,
        "last_stop": "North Terminal",
        "status_text": "Arrived"
    }
}

# ==================== API ENDPOINTS ====================
@app.route('/api/buses', methods=['GET'])
def get_buses():
    """Get all buses"""
    return jsonify(buses)

@app.route('/api/bus/<bus_id>', methods=['GET'])
def get_bus(bus_id):
    """Get specific bus details"""
    if bus_id in buses:
        return jsonify(buses[bus_id])
    return jsonify({"error": "Bus not found"}), 404

@app.route('/api/bus/<bus_id>/track', methods=['GET'])
def track_bus(bus_id):
    """Track specific bus"""
    if bus_id in buses:
        bus = buses[bus_id]
        return jsonify({
            "id": bus["id"],
            "name": bus["name"],
            "latitude": bus["latitude"],
            "longitude": bus["longitude"],
            "speed": bus["speed"],
            "eta": bus["eta_minutes"],
            "route": bus["route"]
        })
    return jsonify({"error": "Bus not found"}), 404

@app.route('/api/bus/<bus_id>/book', methods=['POST'])
def book_bus(bus_id):
    """Book a seat"""
    if bus_id not in buses:
        return jsonify({"error": "Bus not found"}), 404
    
    bus = buses[bus_id]
    if bus["seats_available"] <= 0:
        return jsonify({"error": "No seats available"}), 400
    
    bus["seats_available"] -= 1
    
    return jsonify({
        "success": True,
        "booking_id": f"BK{bus_id}{int(time.time())}",
        "remaining_seats": bus["seats_available"]
    })

@app.route('/api/fleet/status', methods=['GET'])
def get_fleet_status():
    """Get fleet summary"""
    return jsonify({
        "total_buses": len(buses),
        "active_buses": sum(1 for b in buses.values() if b["status"] in ["on_route", "arrived"]),
        "delayed_buses": 0,
        "total_seats": sum(b["seats_total"] for b in buses.values()),
        "available_seats": sum(b["seats_available"] for b in buses.values())
    })

@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    """Get real-time metrics"""
    return jsonify({
        "seating": {
            "value": 85,
            "label": "Seating %",
            "color": "blue"
        },
        "arriving": {
            "value": 15,
            "label": "Arriving",
            "count": 18
        },
        "cornering": {
            "value": 15,
            "label": "Cornering",
            "count": 18
        },
        "daily_miles": 245.3
    })

@app.route('/api/routes', methods=['GET'])
def get_routes():
    """Get all routes"""
    routes_list = {}
    for bus_id, bus in buses.items():
        route = bus["route"]
        if route not in routes_list:
            routes_list[route] = {
                "name": route,
                "buses": [],
                "status": bus["status"]
            }
        routes_list[route]["buses"].append(bus_id)
    return jsonify(routes_list)

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    """Get complete dashboard data"""
    return jsonify({
        "buses": buses,
        "fleet_status": {
            "active": sum(1 for b in buses.values() if b["status"] == "on_route"),
            "arrived": sum(1 for b in buses.values() if b["status"] == "arrived"),
            "total": len(buses)
        },
        "metrics": {
            "avg_speed": 20,
            "total_distance": 245,
            "fuel_efficiency": 8.5
        }
    })

# ==================== START SERVER ====================
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚌 SAFETRAK BUS TRACKING SYSTEM")
    print("="*60)
    print("🚀 Backend Server Starting...")
    print("📍 API URL: http://0.0.0.0:5000")
    print("🌐 Frontend: http://10.13.248.5:5000")
    print("🚌 Buses Ready: 3 buses loaded")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
