'use client';

import Link from 'next/link';
import { useMemo, useState } from 'react';
import type { FC } from 'react';
import { MAP_REGIONS, searchMaps } from '@svg-maps/data';
import type { MapRegion } from '@svg-maps/data';
import { mapUrl } from '@/lib/paths';

const ALL = 'All regions';

const MapGallery: FC = () => {
  const [query, setQuery] = useState('');
  const [region, setRegion] = useState<MapRegion | typeof ALL>(ALL);

  const maps = useMemo(
    () =>
      searchMaps(
        query,
        region === ALL ? undefined : (region as MapRegion)
      ),
    [query, region]
  );

  return (
    <div>
      <div className="mx-auto mb-8 flex max-w-3xl flex-col gap-3 sm:flex-row">
        <input
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search countries…"
          aria-label="Search maps"
          className="input input-bordered w-full flex-1"
        />
        <select
          value={region}
          onChange={(e) =>
            setRegion(e.target.value as MapRegion | typeof ALL)
          }
          aria-label="Filter by region"
          className="select select-bordered w-full sm:w-48">
          <option value={ALL}>{ALL}</option>
          {MAP_REGIONS.map((r) => (
            <option key={r} value={r}>
              {r}
            </option>
          ))}
        </select>
      </div>

      <p className="text-base-content/60 mb-6 text-center text-sm" aria-live="polite">
        {maps.length} {maps.length === 1 ? 'map' : 'maps'}
      </p>

      <div className="grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5">
        {maps.map((m) => (
          <Link
            key={m.code}
            href={`/maps/${m.code}/`}
            className="card rounded-box border border-base-300 bg-base-200 hover:border-primary/50 group flex flex-col overflow-hidden transition-colors">
            <div className="bg-base-100 flex aspect-[4/3] items-center justify-center p-4">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                src={mapUrl(m.file)}
                alt={`${m.name} map`}
                loading="lazy"
                className="max-h-full max-w-full object-contain transition-transform group-hover:scale-105"
              />
            </div>
            <div className="px-3 py-2.5">
              <div className="text-sm font-semibold">{m.name}</div>
              <div className="text-base-content/50 text-xs">
                {m.code}.svg · {m.region}
              </div>
            </div>
          </Link>
        ))}
      </div>

      {maps.length === 0 && (
        <p className="text-base-content/60 py-16 text-center">
          No maps match “{query}”.
        </p>
      )}
    </div>
  );
};

export default MapGallery;
