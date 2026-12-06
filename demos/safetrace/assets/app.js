const scenarios = {
  bike: {
    name: "E-bike tracker A1",
    battery: "76%",
    status: "Online",
    alert: "Device stable; geofence monitoring active",
    tag: "Campus geofence",
    signal: "Stable",
    mode: "Campus vehicle protection",
    title: "E-bike protection scenario",
    summary:
      "A campus or residential workflow for checking location, reviewing movement, and recording a geofence event.",
    points: [
      "Review the latest simulated position and route.",
      "Trigger a geofence event and preserve the event context.",
      "Keep a short, readable log for follow-up."
    ],
    path: "M56 204 C101 174 91 123 145 123 C203 123 212 78 304 61",
    start: [56, 204],
    logs: [
      ["09:18", "Device entered the campus parking area."],
      ["09:29", "Geofence monitoring remained active."],
      ["09:41", "Latest position and movement path recorded."]
    ]
  },
  luggage: {
    name: "Luggage tag Pro",
    battery: "64%",
    status: "In transit",
    alert: "Location updated during transit",
    tag: "Airport arrival zone",
    signal: "Cross-zone update",
    mode: "Cross-border luggage tracking",
    title: "Luggage protection scenario",
    summary:
      "A travel workflow for reviewing location updates at handoff points and keeping a trace of route changes.",
    points: [
      "Represent check-in, transfer, and arrival checkpoints.",
      "Replay the latest simulated movement path.",
      "Escalate an unexpected zone change for review."
    ],
    path: "M34 62 C84 84 117 56 156 92 C204 135 255 98 326 148",
    start: [34, 62],
    logs: [
      ["14:06", "Position updated within the transit chain."],
      ["14:19", "Movement across a checkpoint recorded."],
      ["14:27", "Route history available for review."]
    ]
  },
  asset: {
    name: "Equipment case S1",
    battery: "82%",
    status: "Guard mode",
    alert: "Low-power monitoring active",
    tag: "Exhibition area",
    signal: "Low power",
    mode: "High-value equipment protection",
    title: "Equipment protection scenario",
    summary:
      "A lightweight monitoring workflow for camera gear, sample cases, and other high-value equipment.",
    points: [
      "Record a device-to-asset assignment.",
      "Monitor for unexpected movement while the asset is unattended.",
      "Preserve the most recent state for an incident review."
    ],
    path: "M42 214 C85 188 135 210 168 160 C198 112 232 129 318 84",
    start: [42, 214],
    logs: [
      ["16:08", "Device assigned to the equipment case."],
      ["16:42", "Low-power guard mode activated."],
      ["17:10", "Latest position and state change recorded."]
    ]
  }
};

const tabs = document.querySelectorAll(".scenario-tab");
const routePath = document.querySelector("#routePath");
const movingDot = document.querySelector("#movingDot");
const geofenceRing = document.querySelector("#geofenceRing");
const mapTag = document.querySelector("#mapTag");
const mapAlert = document.querySelector("#mapAlert");
const deviceName = document.querySelector("#deviceName");
const batteryValue = document.querySelector("#batteryValue");
const deviceStatus = document.querySelector("#deviceStatus");
const signalValue = document.querySelector("#signalValue");
const scenarioTitle = document.querySelector("#scenarioTitle");
const scenarioMode = document.querySelector("#scenarioMode");
const scenarioSummary = document.querySelector("#scenarioSummary");
const scenarioPoints = document.querySelector("#scenarioPoints");
const eventLog = document.querySelector("#eventLog");

let activeScenario = "bike";

function renderLogs(logs) {
  eventLog.replaceChildren(
    ...logs.map(([time, message]) => {
      const item = document.createElement("li");
      const timestamp = document.createElement("strong");
      const detail = document.createElement("span");
      timestamp.textContent = time;
      detail.textContent = message;
      item.append(timestamp, detail);
      return item;
    })
  );
}

function setScenario(key) {
  activeScenario = key;
  const data = scenarios[key];

  tabs.forEach((tab) => tab.classList.toggle("active", tab.dataset.scenario === key));
  routePath.setAttribute("d", data.path);
  movingDot.setAttribute("cx", data.start[0]);
  movingDot.setAttribute("cy", data.start[1]);
  mapTag.textContent = data.tag;
  mapAlert.textContent = data.alert;
  mapAlert.classList.toggle("warning", key === "luggage");
  deviceName.textContent = data.name;
  batteryValue.textContent = data.battery;
  deviceStatus.textContent = data.status;
  signalValue.textContent = data.signal;
  scenarioTitle.textContent = data.title;
  scenarioMode.textContent = data.mode;
  scenarioSummary.textContent = data.summary;
  scenarioPoints.replaceChildren(
    ...data.points.map((point) => {
      const item = document.createElement("li");
      item.textContent = point;
      return item;
    })
  );
  renderLogs(data.logs);
  geofenceRing.classList.remove("is-alert");
}

function replayRoute() {
  const length = routePath.getTotalLength();
  const start = performance.now();
  const duration = 2200;

  function tick(now) {
    const progress = Math.min((now - start) / duration, 1);
    const point = routePath.getPointAtLength(length * progress);
    movingDot.setAttribute("cx", point.x);
    movingDot.setAttribute("cy", point.y);
    if (progress < 1) requestAnimationFrame(tick);
  }

  requestAnimationFrame(tick);
}

function appendEvent(status, alert, message) {
  mapAlert.textContent = alert;
  mapAlert.classList.add("warning");
  deviceStatus.textContent = status;
  renderLogs([...scenarios[activeScenario].logs, ["Now", message]]);
}

tabs.forEach((tab) => tab.addEventListener("click", () => setScenario(tab.dataset.scenario)));
document.querySelector("#replayRoute").addEventListener("click", replayRoute);
document.querySelector("#triggerFence").addEventListener("click", () => {
  geofenceRing.classList.add("is-alert");
  appendEvent("Review needed", "Geofence event recorded", "Geofence status changed; position preserved for review.");
});
document.querySelector("#triggerSos").addEventListener("click", () => {
  appendEvent("SOS active", "Emergency workflow started", "SOS event started; position and device state preserved.");
});

setScenario("bike");

const captureMode = new URLSearchParams(window.location.search).get("capture");
if (captureMode === "geofence") {
  document.body.classList.add("capture-mode");
  geofenceRing.classList.add("is-alert");
  appendEvent("Review needed", "Geofence event recorded", "Asset crossed the electronic boundary; position and device state preserved for review.");
}
