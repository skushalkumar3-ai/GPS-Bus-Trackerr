// Initialize Socket.IO connection
const socket = io();

let map;
let markers = {};
let buses = {};

// Initialize map on page load
window.addEventListener('DOMContentLoaded', () => {
    initializeMap();
    loadBuses();
    setupEventListeners();
    setupSocketListeners();
});

// Initialize Leaflet Map
function initializeMap() {
    // Default center: Your college location (change coordinates)
    const collegeCoords = [15.3975, 75.8890];
    
    map = L.map('map').setView(collegeCoords, 15);
    
    // Add OpenStreetMap tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors',
        maxZoom: 19
    }).addTo(map);
}

// Load buses from backend
async function loadBuses() {
    try {
        const response = await fetch('/api/buses');
        buses = await response.json();
        displayBuses();
        updateMapMarkers();
    } catch (error) {
        console.error('Error loading buses:', error);
    }
}

// Display buses in list
function displayBuses() {
    const busList = document.getElementById('busList');
    busList.innerHTML = '';

    Object.entries(buses).forEach(([busId, busData]) => {
        const card = createBusCard(busId, busData);
        busList.appendChild(card);
    });
}

// Create bus card element
function createBusCard(busId, busData) {
    const card = document.createElement('div');
    card.className = 'bus-card';
    card.onclick = () => showBusDetails(busId, busData);

    const seatsPercentage = Math.round((busData.seats_available / busData.seats_total) * 100);
    const statusClass = busData.status === 'running' ? 'status-running' : 'status-stopped';

    card.innerHTML = `
        <h3>${busData.name}</h3>
        <div class="bus-info">
            <div class="info-item">
                <span class="info-label">🕐 Timing:</span>
                <span>${busData.timing}</span>
            </div>
            <div class="info-item">
                <span class="info-label">⚡ Speed:</span>
                <span>${busData.speed} km/h</span>
            </div>
        </div>
        <div class="bus-info" style="margin-top: 10px;">
            <div class="info-item">
                <span class="info-label">📍 Status:</span>
                <span class="status-badge ${statusClass}">${busData.status.toUpperCase()}</span>
            </div>
        </div>
        <div class="seats-info">
            <strong>💺 Available Seats: ${busData.seats_available}/${busData.seats_total}</strong>
            <div style="width: 100%; background: #e0e0e0; height: 8px; border-radius: 4px; margin-top: 6px;">
                <div style="width: ${seatsPercentage}%; height: 100%; background: #4caf50; border-radius: 4px;"></div>
            </div>
            <small style="display: block; margin-top: 4px;">${seatsPercentage}% available</small>
        </div>
    `;

    return card;
}

// Update map markers for all buses
function updateMapMarkers() {
    Object.entries(buses).forEach(([busId, busData]) => {
        const { latitude, longitude } = busData;

        if (markers[busId]) {
            // Update existing marker
            markers[busId].setLatLng([latitude, longitude]);
        } else {
            // Create new marker
            const icon = busData.status === 'running' 
                ? '🚌' 
                : '🛑';
            
            const marker = L.marker([latitude, longitude], {
                title: busData.name
            }).addTo(map);

            marker.bindPopup(`
                <strong>${busData.name}</strong><br>
                Speed: ${busData.speed} km/h<br>
                Seats: ${busData.seats_available}/${busData.seats_total}<br>
                Status: ${busData.status}
            `);

            markers[busId] = marker;
        }
    });
}

// Show bus details in modal
function showBusDetails(busId, busData) {
    const modal = document.getElementById('busModal');
    const modalBody = document.getElementById('modalBody');

    const occupancy = Math.round(
        ((busData.seats_total - busData.seats_available) / busData.seats_total) * 100
    );

    modalBody.innerHTML = `
        <h2>🚌 ${busData.name}</h2>
        <div style="margin-top: 20px;">
            <p><strong>📍 Current Location:</strong> (${busData.latitude.toFixed(4)}, ${busData.longitude.toFixed(4)})</p>
            <p><strong>🕐 Timing:</strong> ${busData.timing}</p>
            <p><strong>⚡ Current Speed:</strong> ${busData.speed} km/h</p>
            <p><strong>📊 Status:</strong> <span class="status-badge ${busData.status === 'running' ? 'status-running' : 'status-stopped'}">${busData.status.toUpperCase()}</span></p>
            
            <h3 style="margin-top: 20px;">💺 Seat Information</h3>
            <p>Available: ${busData.seats_available} / Total: ${busData.seats_total}</p>
            <div style="width: 100%; background: #e0e0e0; height: 20px; border-radius: 10px; overflow: hidden;">
                <div style="width: ${(busData.seats_available / busData.seats_total) * 100}%; height: 100%; background: #4caf50;"></div>
            </div>
            <p style="margin-top: 10px;"><strong>Occupancy: ${occupancy}%</strong></p>
            
            <button onclick="bookSeat('${busId}')" style="
                margin-top: 20px;
                padding: 10px 20px;
                background: #667eea;
                color: white;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-size: 1em;
                font-weight: bold;
                width: 100%;
            ">🎫 Book Seat</button>
        </div>
    `;

    modal.classList.add('active');
}

// Book seat placeholder
function bookSeat(busId) {
    alert(`✅ Seat booking feature coming soon for ${busId}!\n\nIn the full version, integrate with a payment gateway.`);
}

// Setup event listeners
function setupEventListeners() {
    // Close modal
    const modal = document.getElementById('busModal');
    const closeBtn = document.querySelector('.close');
    
    closeBtn.onclick = () => modal.classList.remove('active');
    
    window.onclick = (event) => {
        if (event.target === modal) {
            modal.classList.remove('active');
        }
    };

    // Map controls
    document.getElementById('centerBtn').onclick = () => {
        map.setView([15.3975, 75.8890], 15);
    };

    document.getElementById('refreshBtn').onclick = loadBuses;
}

// Setup Socket.IO listeners for real-time updates
function setupSocketListeners() {
    socket.on('connect', () => {
        console.log('✅ Connected to server for real-time updates');
        socket.emit('request_buses');
    });

    socket.on('bus_update', (data) => {
        console.log('📍 Bus update received:', data);
        const { bus_id, data: busData } = data;
        buses[bus_id] = busData;
        displayBuses();
        updateMapMarkers();
    });

    socket.on('buses_data', (busesData) => {
        buses = busesData;
        displayBuses();
        updateMapMarkers();
    });
}
