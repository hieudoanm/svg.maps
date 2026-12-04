import { describe, expect, it } from 'vitest';
import { getMap, MAPS, MAP_REGIONS, mapsInRegion, searchMaps } from '../src';

describe('map catalog contract', () => {
  it('has 120 entries with unique codes', () => {
    expect(MAPS).toHaveLength(120);
    expect(new Set(MAPS.map((m) => m.code)).size).toBe(MAPS.length);
  });

  it('file names match code stems and end in .svg', () => {
    for (const m of MAPS) {
      expect(m.file).toBe(`${m.code}.svg`);
    }
  });

  it('every region is declared in MAP_REGIONS', () => {
    for (const m of MAPS) {
      expect(MAP_REGIONS).toContain(m.region);
    }
  });

  it('getMap resolves known codes only', () => {
    expect(getMap('can')?.name).toBe('Canada');
    expect(getMap('zzz')).toBeUndefined();
  });

  it('searchMaps matches name, code and region', () => {
    expect(searchMaps('canada').map((m) => m.code)).toEqual(['can']);
    expect(searchMaps('gbr').map((m) => m.code)).toEqual(['gbr']);
    expect(searchMaps('', 'Africa').length).toBeGreaterThan(10);
    expect(searchMaps('atlantis')).toHaveLength(0);
  });

  it('mapsInRegion filters correctly', () => {
    expect(mapsInRegion('Oceania').map((m) => m.code).sort()).toEqual([
      'aus',
      'nzl',
    ]);
  });
});
