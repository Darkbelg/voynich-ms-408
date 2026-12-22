// Coordinates in each source image and in the unscaled PNG contact sheets.
const sheets = [];
records.forEach((r, i) => {
  const [, , , w, h] = sources[r.scan];
  const [l, t, x, y] = r.box;
  r.left = Math.max(0, l - 9);
  r.topEdge = Math.max(0, t - 9);
  r.w = Math.min(w, x + 9) - r.left;
  r.h = Math.min(h, y + 9) - r.topEdge;
  r.page = r.held ? 20 : Math.floor(i / 100);
  const group = sheets[r.page] ??= {members: [], w: 0, h: 0};
  r.order = group.members.length;
  group.members.push(r);
  group.w = Math.max(group.w, r.w);
  group.h = Math.max(group.h, r.h);
});
