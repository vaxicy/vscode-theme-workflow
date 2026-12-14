// Aquarelle Studio Theme — five watercolour washes
import { readFile } from 'node:fs/promises';

const WASHES = {
  rose: '#FCD9E1',
  sage: '#EDF6D2',
  sky: '#D6F6FC',
  ochre: '#F8E0D4',
  lilac: '#F1E1FD',
  ink: '#3A3450',
};

export class Studio {
  constructor(name = 'Studio') {
    this.name = name;
    this.palette = WASHES;
    this.washes = Object.keys(WASHES).filter((k) => k !== 'ink');
  }

  blend(from, to, ratio = 0.5) {
    const parse = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
    const [a, b] = [parse(from), parse(to)];
    return '#' + a.map((v, i) => Math.round(v * (1 - ratio) + b[i] * ratio)
      .toString(16).padStart(2, '0')).join('');
  }

  async readWash(file) {
    const content = await readFile(file, 'utf8');
    return { studio: this.name, washes: this.washes.length,
             lines: content.split('\n').filter(Boolean).length, content };
  }
}

const studio = new Studio();
console.log(`blended wash: ${studio.blend(WASHES.rose, WASHES.sky)}`);
