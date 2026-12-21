// Unpacks my-portfolio-upload.zip (screenshots uploaded as one file) into src/assets/shots/ before every build.
// Dependency-free: reads the zip with Node's built-in zlib. Only paths under src/assets/shots/ are written.
// When the images are uploaded as normal files, delete the zip and this script and the two npm hooks.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { inflateRawSync } from 'node:zlib';
import { dirname } from 'node:path';

const zipPath = 'my-portfolio-upload.zip';
if (!existsSync(zipPath)) process.exit(0);

const buf = readFileSync(zipPath);
const eocd = buf.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
if (eocd < 0) throw new Error(`${zipPath} is not a zip file`);
const count = buf.readUInt16LE(eocd + 10);
let off = buf.readUInt32LE(eocd + 16);
let written = 0;

for (let i = 0; i < count; i++) {
  if (buf.readUInt32LE(off) !== 0x02014b50) throw new Error('Bad zip directory');
  const method = buf.readUInt16LE(off + 10);
  const csize = buf.readUInt32LE(off + 20);
  const nlen = buf.readUInt16LE(off + 28);
  const elen = buf.readUInt16LE(off + 30);
  const clen = buf.readUInt16LE(off + 32);
  const local = buf.readUInt32LE(off + 42);
  const name = buf.toString('utf8', off + 46, off + 46 + nlen);
  off += 46 + nlen + elen + clen;
  if (name.endsWith('/') || !name.startsWith('src/assets/shots/') || name.includes('..')) continue;
  const start = local + 30 + buf.readUInt16LE(local + 26) + buf.readUInt16LE(local + 28);
  const data = buf.subarray(start, start + csize);
  mkdirSync(dirname(name), { recursive: true });
  writeFileSync(name, method === 0 ? data : inflateRawSync(data));
  written++;
}
console.log(`unpack-shots: wrote ${written} file(s) from ${zipPath}`);
