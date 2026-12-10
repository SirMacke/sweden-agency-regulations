// In-page helper: pack files fetched in a browser tab into one uncompressed ustar
// archive and trigger a single download (one Save dialog instead of one per file).
// Paste into the tab with the javascript tool, then:
//   tarDownload([{name: 'pdf/X.pdf', data: Uint8Array}, ...], 'collection-YYYY-MM-DD.tar')
// Names must be ASCII and at most 100 bytes.
window.makeTar = (files) => {
  const enc = new TextEncoder();
  const parts = [];
  const oct = (n, len) => n.toString(8).padStart(len - 1, '0') + '\0';
  const mtime = Math.floor(Date.now() / 1000);
  for (const f of files) {
    const h = new Uint8Array(512);
    const nm = enc.encode(f.name);
    if (nm.length > 100 || /[^\x20-\x7e]/.test(f.name)) throw new Error('bad tar name: ' + f.name);
    h.set(nm, 0);
    h.set(enc.encode(oct(0o644, 8)), 100);
    h.set(enc.encode(oct(0, 8)), 108);
    h.set(enc.encode(oct(0, 8)), 116);
    h.set(enc.encode(oct(f.data.length, 12)), 124);
    h.set(enc.encode(oct(mtime, 12)), 136);
    h.set(enc.encode('        '), 148);
    h[156] = 48; // '0' regular file
    h.set(enc.encode('ustar\0'), 257);
    h.set(enc.encode('00'), 263);
    let sum = 0;
    for (const b of h) sum += b;
    h.set(enc.encode(sum.toString(8).padStart(6, '0') + '\0 '), 148);
    parts.push(h, f.data);
    const pad = (512 - (f.data.length % 512)) % 512;
    if (pad) parts.push(new Uint8Array(pad));
  }
  parts.push(new Uint8Array(1024));
  return new Blob(parts, { type: 'application/x-tar' });
};

window.tarDownload = (files, filename) => {
  const blob = window.makeTar(files);
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 600000);
  return { files: files.length, bytes: blob.size };
};
