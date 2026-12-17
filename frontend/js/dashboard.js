
// ==========================================
// IoT SENSOR MONITORING DASHBOARD
// Improved Version
// ==========================================

const API_URL = "http://127.0.0.1:8000";
const REFRESH_INTERVAL = 5000;
const MAX_READINGS = 20;

// Chart instances
let temperatureChart = null;
let humidityChart = null;
let co2Chart = null;

// Prevent overlapping refresh requests
let isDashboardLoading = false;


// ==========================================
// 1. HELPER FUNCTIONS
// ==========================================

function getElement(id) {
    const element = document.getElementById(id);

    if (!element) {
        console.error(`HTML element not found: ${id}`);
    }

    return element;
}


function updateText(id, value) {
    const element = document.getElementById(id);

    if (element) {
        element.textContent = value;
    }
}


async function fetchAPI(endpoint) {

    const response = await fetch(`${API_URL}${endpoint}`);

    if (!response.ok) {
        throw new Error(
            `API Error ${response.status}: ${response.statusText}`
        );
    }

    return await response.json();
}


// ==========================================
// 2. FETCH SENSOR STATISTICS
// ==========================================

async function loadSensorStats() {

    try {

        const data = await fetchAPI("/sensors/stats/overview");

        updateText("total-sensors", data.total_sensors ?? 0);
        updateText("active-sensors", data.active_sensors ?? 0);
        updateText("inactive-sensors", data.inactive_sensors ?? 0);
        updateText("maintenance-sensors", data.maintenance_sensors ?? 0);

        console.log("Sensor statistics loaded successfully.");

    } catch (error) {

        console.error("Sensor statistics error:", error);

    }
}


// ==========================================
// 3. FETCH RECENT SENSOR READINGS
// ==========================================

async function loadRecentReadings() {

    try {

        const readings = await fetchAPI(
            `/readings/recent?limit=${MAX_READINGS}`
        );

        if (!Array.isArray(readings)) {
            throw new Error("Invalid readings response.");
        }

        if (readings.length === 0) {

            console.warn("No sensor readings available.");

            const tableBody = document.getElementById("readings-table");

            if (tableBody) {
                tableBody.innerHTML =
                    `<tr><td colspan="5">No readings available</td></tr>`;
            }

            return;
        }

        // Validate reading structure
        const validReadings = readings.filter(reading =>
            Number.isFinite(Number(reading.temperature)) &&
            Number.isFinite(Number(reading.humidity)) &&
            Number.isFinite(Number(reading.co2)) &&
            reading.recorded_at
        );

        if (validReadings.length === 0) {
            throw new Error("No valid sensor readings found.");
        }

        // Update dashboard components
        updateLatestReadings(validReadings[0]);
        updateReadingsTable(validReadings);
        updateCharts(validReadings);

        updateText(
            "last-updated",
            `Updated ${new Date().toLocaleTimeString()}`
        );

        console.log("Sensor readings loaded successfully.");

    } catch (error) {

        console.error("Readings error:", error);

    }
}


// ==========================================
// 4. UPDATE LATEST READING CARDS
// ==========================================

function updateLatestReadings(reading) {

    updateText(
        "temperature-value",
        `${Number(reading.temperature).toFixed(2)} °C`
    );

    updateText(
        "humidity-value",
        `${Number(reading.humidity).toFixed(2)} %`
    );

    updateText(
        "co2-value",
        `${Number(reading.co2).toFixed(0)} ppm`
    );
}


// ==========================================
// 5. UPDATE SENSOR READINGS TABLE
// ==========================================

function updateReadingsTable(readings) {

    const tableBody = getElement("readings-table");

    if (!tableBody) return;

    tableBody.innerHTML = "";

    readings.forEach(reading => {

        const row = document.createElement("tr");

        const values = [

            reading.sensor_id,

            `${Number(reading.temperature).toFixed(2)} °C`,

            `${Number(reading.humidity).toFixed(2)} %`,

            `${Number(reading.co2).toFixed(0)} ppm`,

            new Date(reading.recorded_at).toLocaleString()

        ];

        values.forEach(value => {

            const cell = document.createElement("td");

            cell.textContent = value;

            row.appendChild(cell);

        });

        tableBody.appendChild(row);

    });
}


// ==========================================
// 6. CREATE SENSOR CHART
// ==========================================

function createChart(canvasId, label, readings, field, unit, color) {

    const canvas = getElement(canvasId);

    if (!canvas) return null;

    if (typeof Chart === "undefined") {

        console.error(
            "Chart.js is not loaded. Check index.html."
        );

        return null;
    }

    const chronologicalReadings = [...readings].reverse();

    const labels = chronologicalReadings.map(reading =>
        new Date(reading.recorded_at).toLocaleTimeString()
    );

    const values = chronologicalReadings.map(reading =>
        Number(reading[field])
    );

    return new Chart(canvas, {

        type: "line",

        data: {

            labels: labels,

            datasets: [{

                label: label,

                data: values,

                borderColor: color,

                backgroundColor: color + "20",

                borderWidth: 2.5,

                tension: 0.35,

                fill: true,

                pointRadius: 3,

                pointHoverRadius: 6

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            animation: {
                duration: 500
            },

            interaction: {
                intersect: false,
                mode: "index"
            },

            plugins: {

                legend: {
                    display: true,
                    position: "top"
                },

                tooltip: {
                    backgroundColor: "#10243a",
                    padding: 12
                }

            },

            scales: {

                x: {
                    grid: {
                        display: false
                    },

                    ticks: {
                        maxTicksLimit: 8
                    }
                },

                y: {

                    title: {
                        display: true,
                        text: unit
                    }

                }

            }

        }

    });

}


// ==========================================
// 7. UPDATE SENSOR CHARTS
// ==========================================

function updateCharts(readings) {

    const chronologicalReadings = [...readings].reverse();

    const labels = chronologicalReadings.map(reading =>
        new Date(reading.recorded_at).toLocaleTimeString()
    );

    const temperatureValues = chronologicalReadings.map(reading =>
        Number(reading.temperature)
    );

    const humidityValues = chronologicalReadings.map(reading =>
        Number(reading.humidity)
    );

    const co2Values = chronologicalReadings.map(reading =>
        Number(reading.co2)
    );


    // Create charts on first load

    if (!temperatureChart) {

        temperatureChart = createChart(
            "temperatureChart",
            "Temperature",
            readings,
            "temperature",
            "°C",
            "#e76f51"
        );

    }


    if (!humidityChart) {

        humidityChart = createChart(
            "humidityChart",
            "Humidity",
            readings,
            "humidity",
            "%",
            "#2788d8"
        );

    }


    if (!co2Chart) {

        co2Chart = createChart(
            "co2Chart",
            "CO2",
            readings,
            "co2",
            "ppm",
            "#14b8a6"
        );

    }


    // Update existing charts

    const chartUpdates = [

        [temperatureChart, temperatureValues],

        [humidityChart, humidityValues],

        [co2Chart, co2Values]

    ];

    chartUpdates.forEach(([chart, values]) => {

        if (!chart) return;

        chart.data.labels = labels;

        chart.data.datasets[0].data = values;

        chart.update("none");

    });

}


// ==========================================
// 8. LOAD COMPLETE DASHBOARD
// ==========================================

async function loadDashboard() {

    if (isDashboardLoading) return;

    isDashboardLoading = true;

    try {

        await Promise.all([

            loadSensorStats(),

            loadRecentReadings()

        ]);

    } catch (error) {

        console.error("Dashboard loading error:", error);

    } finally {

        isDashboardLoading = false;

    }

}


// ==========================================
// 9. START DASHBOARD
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    console.log("IoT Sensor Monitoring Dashboard started.");

    // Initial dashboard loading
    loadDashboard();

    // Refresh every 5 seconds
    setInterval(loadDashboard, REFRESH_INTERVAL);

});
