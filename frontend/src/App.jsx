import { useEffect, useState } from 'react';
import DeckGL from '@deck.gl/react';
import { PathLayer, ScatterplotLayer } from '@deck.gl/layers';
import useLiveState from './useLiveState.js';

const VEHICLE_COLORS = { car: [90, 170, 255], bus: [255, 190, 60], truck: [220, 120, 255] };
const SIGNAL_COLORS = { NS: [80, 200, 120], EW: [80, 200, 120], Y: [255, 190, 60], R: [230, 80, 80] };
const HALF = 0.00024; // length of the signal bar, in degrees

// A bar through the junction that points along the road axis that has green.
function signalBar(feature, phase) {
  const [lon, lat] = feature.geometry.coordinates;
  if (phase === 'EW') return [[lon - HALF, lat], [lon + HALF, lat]];
  if (phase === 'NS') return [[lon, lat - HALF], [lon, lat + HALF]];
  return [[lon - HALF / 3, lat], [lon + HALF / 3, lat]];
}

export default function App() {
  const [network, setNetwork] = useState(null);
  const [error, setError] = useState(null);
  const { state, connected } = useLiveState();

  useEffect(() => {
    fetch('/network.geojson')
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        return r.json();
      })
      .then(setNetwork)
      .catch((e) => setError(e.message));
  }, []);

  if (error) return <div className="panel">Could not load network.geojson: {error}</div>;
  if (!network) return <div className="panel">Loading city grid...</div>;

  const roads = network.features.filter((f) => f.properties.kind === 'road');
  const signals = network.features.filter((f) => f.properties.kind === 'signal');
  const [longitude, latitude] = network.center;

  const layers = [
    new PathLayer({
      id: 'roads',
      data: roads,
      getPath: (f) => f.geometry.coordinates,
      getColor: [88, 104, 128],
      getWidth: (f) => f.properties.lanes * 3.2, // metres
      widthMinPixels: 2,
      pickable: true,
    }),
    new PathLayer({
      id: 'signals',
      data: signals,
      getPath: (f) => signalBar(f, state?.signals[f.properties.id]),
      getColor: (f) => SIGNAL_COLORS[state?.signals[f.properties.id]] ?? [130, 140, 150],
      getWidth: 5,
      widthMinPixels: 4,
      pickable: true,
      updateTriggers: { getPath: state, getColor: state },
    }),
    new ScatterplotLayer({
      id: 'vehicles',
      data: state?.vehicles ?? [],
      getPosition: (v) => v.position,
      getFillColor: (v) => VEHICLE_COLORS[v.type] ?? VEHICLE_COLORS.car,
      getRadius: (v) => (v.type === 'car' ? 3.5 : 5),
      radiusMinPixels: 3,
      pickable: true,
    }),
  ];

  return (
    <>
      <div className="panel">
        <h1>EcoTwin</h1>
        <p>{connected ? 'Live' : 'Waiting for the server...'}</p>
        {state && (
          <>
            <p>Simulation time: {Math.floor(state.time / 60)} min {Math.floor(state.time % 60)} s</p>
            <p>Vehicles: {state.vehicles.length} ({state.halted} halted)</p>
            <p>Total CO2: {state.total_co2_kg.toFixed(1)} kg</p>
          </>
        )}
        <p>Blue: car, orange: bus, purple: truck</p>
        <p>Bar at junction: road with green (orange: changing)</p>
      </div>
      <DeckGL
        initialViewState={{ longitude, latitude, zoom: 14.8 }}
        controller
        layers={layers}
        getTooltip={({ object }) => {
          if (!object) return null;
          if (object.properties) return `${object.properties.kind}: ${object.properties.id}`;
          return `${object.type} ${object.id}: ${object.speed} m/s, ${object.co2} g CO2/s`;
        }}
      />
    </>
  );
}
