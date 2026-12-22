import { useEffect, useState } from 'react';
import DeckGL from '@deck.gl/react';
import { PathLayer, ScatterplotLayer } from '@deck.gl/layers';

export default function App() {
  const [network, setNetwork] = useState(null);
  const [error, setError] = useState(null);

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
    new ScatterplotLayer({
      id: 'signals',
      data: signals,
      getPosition: (f) => f.geometry.coordinates,
      getRadius: 9,
      radiusMinPixels: 4,
      getFillColor: [80, 200, 120],
      pickable: true,
    }),
  ];

  return (
    <>
      <div className="panel">
        <h1>EcoTwin</h1>
        <p>{roads.length} road segments</p>
        <p>{signals.length} signalised junctions</p>
      </div>
      <DeckGL
        initialViewState={{ longitude, latitude, zoom: 14.8 }}
        controller
        layers={layers}
        getTooltip={({ object }) => object && `${object.properties.kind}: ${object.properties.id}`}
      />
    </>
  );
}
