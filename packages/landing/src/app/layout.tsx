import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import type { FC, ReactNode } from 'react';
import Footer from '@/components/molecules/Footer';
import Navbar from '@/components/molecules/Navbar';
import { BASE } from '@/lib/paths';
import './globals.css';

const THEME_INIT_SCRIPT = `(function(){try{var t=localStorage.getItem('svg-maps-theme');if(!t){t='svg-maps-dark';}document.documentElement.setAttribute('data-theme',t);}catch(e){}})();`;

const inter = Inter({ subsets: ['latin'] });

const GITHUB = 'https://github.com/hieudoanm/svg.maps';
const LOGO = `${BASE}/logo.svg`;

const NAV_LINKS: { label: string; href: string }[] = [
  { label: 'Atlas', href: '/#atlas' },
];

const DESCRIPTION =
  'svg.maps — a collection of country and world maps as clean, resolution-independent SVGs. Browse the atlas, preview every map, and download the raw SVG.';

export const metadata: Metadata = {
  metadataBase: new URL('https://hieudoanm.github.io/svg.maps/'),
  title: {
    default: 'svg.maps — country & world maps as SVG',
    template: '%s — svg.maps',
  },
  description: DESCRIPTION,
  keywords: [
    'SVG maps',
    'country maps',
    'world map',
    'vector maps',
    'MapSVG',
    'free SVG assets',
  ],
  authors: [{ name: 'Hieu Doan', url: 'https://hieudoanm.github.io' }],
  category: 'design',
  openGraph: {
    siteName: 'svg.maps',
    type: 'website',
    title: 'svg.maps — country & world maps as SVG',
    description: DESCRIPTION,
    url: 'https://hieudoanm.github.io/svg.maps/',
  },
  twitter: { card: 'summary' },
  icons: {
    icon: [
      { url: `${BASE}/favicon.svg`, type: 'image/svg+xml' },
    ],
  },
};

const JSON_LD = {
  '@context': 'https://schema.org',
  '@graph': [
    {
      '@type': 'WebSite',
      name: 'svg.maps',
      url: 'https://hieudoanm.github.io/svg.maps/',
      description: DESCRIPTION,
    },
    {
      '@type': 'CollectionPage',
      name: 'svg.maps atlas',
      url: 'https://hieudoanm.github.io/svg.maps/',
    },
    {
      '@type': 'SoftwareSourceCode',
      name: 'svg.maps',
      codeRepository: 'https://github.com/hieudoanm/svg.maps',
      programmingLanguage: ['TypeScript', 'SVG'],
      license: 'https://opensource.org/licenses/MIT',
    },
  ],
};

interface RootLayoutProps {
  children: ReactNode;
}

const RootLayout: FC<RootLayoutProps> = ({ children }) => (
  <html
    lang="en"
    data-theme="svg-maps-dark"
    suppressHydrationWarning
    className={`scroll-smooth antialiased motion-reduce:scroll-auto ${inter.className}`}>
    <body
      suppressHydrationWarning
      className="bg-base-100 text-base-content m-0 leading-relaxed">
      <script dangerouslySetInnerHTML={{ __html: THEME_INIT_SCRIPT }} />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(JSON_LD) }}
      />
      <Navbar
        name="svg.maps"
        logoSrc={LOGO}
        links={NAV_LINKS}
        githubUrl={GITHUB}
      />
      {children}
      <Footer
        name="svg.maps"
        tagline="country & world maps as SVG · MIT licensed"
        githubUrl={GITHUB}
      />
    </body>
  </html>
);

export default RootLayout;
