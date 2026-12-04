import type { Metadata } from 'next';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import type { FC } from 'react';
import { getMap, MAPS } from '@svg-maps/data';
import { mapUrl } from '@/lib/paths';
import { PiArrowLeft, PiDownloadSimple } from 'react-icons/pi';

interface MapPageProps {
  params: Promise<{ code: string }>;
}

export function generateStaticParams() {
  return MAPS.map((m) => ({ code: m.code }));
}

export async function generateMetadata({
  params,
}: MapPageProps): Promise<Metadata> {
  const { code } = await params;
  const map = getMap(code);
  if (!map) return {};
  return {
    title: `${map.name} map`,
    description: `Download ${map.name} as a clean, resolution-independent SVG (${map.code}.svg).`,
    alternates: { canonical: `/maps/${map.code}/` },
  };
}

const MapPage: FC<MapPageProps> = async ({ params }) => {
  const { code } = await params;
  const map = getMap(code);
  if (!map) notFound();

  const index = MAPS.findIndex((m) => m.code === map.code);
  const prev = MAPS[(index - 1 + MAPS.length) % MAPS.length];
  const next = MAPS[(index + 1) % MAPS.length];

  return (
    <div className="mx-auto w-full max-w-4xl px-5 py-12">
      <Link
        href="/#atlas"
        className="text-base-content/60 hover:text-base-content mb-6 inline-flex items-center gap-1.5 text-sm">
        <PiArrowLeft className="h-4 w-4" /> Back to the atlas
      </Link>

      <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-base-content m-0 text-3xl font-bold tracking-tight md:text-4xl">
            {map.name}
          </h1>
          <p className="text-base-content/60 mt-2 text-sm">
            <code className="bg-base-200 rounded px-1.5 py-0.5">
              {map.file.split('/').pop()}
            </code>{' '}
            · {map.group ? `${map.group} · ` : ''}
            {map.region}
            {map.geoViewBox && (
              <>
                {' '}
                · geoViewBox{' '}
                <code className="bg-base-200 rounded px-1.5 py-0.5">
                  {map.geoViewBox}
                </code>
              </>
            )}
          </p>
        </div>
        <a
          href={mapUrl(map.file)}
          download={map.file.split('/').pop()}
          className="btn btn-primary gap-1.5">
          <PiDownloadSimple className="h-4 w-4" /> Download SVG
        </a>
      </div>

      <div className="card rounded-box border border-base-300 bg-base-200 flex items-center justify-center p-8 md:p-14">
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          src={mapUrl(map.file)}
          alt={`${map.name} map`}
          className="max-h-[70vh] w-full object-contain"
        />
      </div>

      <div className="mt-8 flex items-center justify-between">
        <Link
          href={`/maps/${prev.code}/`}
          className="text-base-content/60 hover:text-base-content text-sm">
          ← {prev.name}
        </Link>
        <Link
          href={`/maps/${next.code}/`}
          className="text-base-content/60 hover:text-base-content text-sm">
          {next.name} →
        </Link>
      </div>
    </div>
  );
};

export default MapPage;
