import type { Metadata, NextPage } from 'next';
import CTA from '@/components/molecules/CTA';
import Features from '@/components/molecules/Features';
import Hero from '@/components/molecules/Hero';
import SectionHead from '@/components/molecules/SectionHead';
import MapGallery from '@/components/routes/maps/MapGallery';
import { MAPS } from '@svg-maps/data';
import {
  PiDownloadSimple,
  PiGlobe,
  PiImages,
  PiVectorThree,
} from 'react-icons/pi';

export const metadata: Metadata = {
  alternates: { canonical: '/' },
};

const GITHUB = 'https://github.com/hieudoanm/svg.maps';

const FEATURES = [
  {
    title: 'Resolution-independent',
    body: 'Every map is a pure SVG path — crisp at any size, from favicon to billboard, with no raster assets to ship.',
    icon: PiVectorThree,
  },
  {
    title: 'One file per country',
    body: `${MAPS.length} maps covering countries across six regions plus the world and Africa continent views — each a single self-contained .svg.`,
    icon: PiGlobe,
  },
  {
    title: 'Drop-in ready',
    body: 'Open the raw SVG or embed it directly — the files carry their own viewBox and need no external styles or scripts.',
    icon: PiImages,
  },
  {
    title: 'Free to use',
    body: 'MIT licensed and committed to the repo, so you can vendor, fork, or remix the whole atlas.',
    icon: PiDownloadSimple,
  },
];

const HomePage: NextPage = () => (
  <>
    <Hero
      title={
        <>
          The world,
          <br />
          <span className="text-primary">in clean SVG</span>
        </>
      }
      description="svg.maps is a hand-picked atlas of country and world maps as resolution-independent SVGs. Browse the collection, preview every map, and grab the raw file — all static, all yours."
      primary={{ label: 'Browse the atlas', href: '/#atlas' }}
      secondary={{
        label: 'View on GitHub',
        href: GITHUB,
        external: true,
      }}
      stats={[
        { value: String(MAPS.length), label: 'maps' },
        { value: '6', label: 'regions' },
        { value: 'MIT', label: 'licensed' },
      ]}
    />

    <section id="atlas" className="mx-auto w-full max-w-7xl scroll-mt-20 px-5 py-12">
      <SectionHead
        title="The atlas"
        description="Search by country name or filter by region — every card links to a dedicated page with the full-size map and a direct SVG download."
      />
      <MapGallery />
      <p className="text-base-content/50 mt-6 text-center text-xs">
        Original MapSVG outlines plus maps from{' '}
        <a
          href="https://www.amcharts.com/svg-maps/"
          target="_blank"
          rel="noreferrer"
          className="link">
          amCharts
        </a>{' '}
        (CC BY 4.0).
      </p>
    </section>

    <Features
      title="Why svg.maps"
      description="A small, focused collection — not a tile service, not a runtime dependency. Just well-formed SVGs you can actually ship."
      features={FEATURES}
    />

    <CTA
      title="Need the raw files?"
      description="Every map is committed to the repository — clone it, vendor the SVGs you need, or download straight from each map page."
      primary={{ label: 'Get the maps', href: '/#atlas' }}
      secondary={{
        label: 'Read the source',
        href: GITHUB,
        external: true,
      }}
    />
  </>
);

export default HomePage;
