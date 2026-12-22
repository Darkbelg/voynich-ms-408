'use strict';

function corners([x, y, r, b]) {
  return [[x, y], [r, y], [r, b], [x, b]];
}

function bounds(points) {
  const x = points.map(p => p[0]), y = points.map(p => p[1]);
  return [Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)];
}

// Positive visual CCW in a y-down coordinate system. Rotate about the
// scan origin, then move the enclosing rectangle to (0,0).
function view(box, degrees) {
  const radians = (degrees % 360) * Math.PI / 180;
  const clean = x => Math.abs(x) < 1e-14 ? 0 : x;
  const c = clean(Math.cos(radians)), s = clean(Math.sin(radians));
  const rotate = (x, y) => [c*x + s*y, c*y - s*x];
  const [l, t, r, b] = bounds(corners(box).map(p => rotate(...p)));
  return {
    width: r-l, height: b-t, matrix: [c, -s, s, c, -l, -t],
    forward(x, y) { return [c*x + s*y - l, c*y - s*x - t]; },
    inverse(u, v) { return [c*(u+l) - s*(v+t), s*(u+l) + c*(v+t)]; }
  };
}

// A dragged rectangle can become an oblique polygon in scan space.
// Clip its edges, never use its enclosing box as the hit test.
function clip(points, box) {
  for (const [axis, edge, sign] of [[0,box[0],1],[1,box[1],1],[0,box[2],-1],[1,box[3],-1]]) {
    const out = [];
    let a = points.at(-1);
    for (const b of points) {
      const inside = p => sign*(p[axis] - edge) >= 0;
      if (inside(a) !== inside(b)) {
        const f = (edge - a[axis]) / (b[axis] - a[axis]);
        const p = a.map((v, i) => v + f*(b[i]-v));
        p[axis] = edge;
        out.push(p);
      }
      if (inside(b)) out.push(b);
      a = b;
    }
    points = out;
  }
  return points;
}

function area(points) {
  if (!points.length) return 0;
  const [x, y] = points[0];
  return Math.abs(points.reduce((sum, p, i) => {
    const q = points[(i+1) % points.length];
    return sum + (p[0]-x)*(q[1]-y) - (q[0]-x)*(p[1]-y);
  }, 0)) / 2;
}

if (typeof module !== 'undefined') module.exports = {view, corners, bounds, clip, area};

// Stored PNGs use 01's pixel-edge convention, including any padding.
// For a ring map the repeated end strips back to a single revolution.
function storedView(record) {
  const {kind, box, width:w, height:h, ccw, cx, cy, radius, overlap:o} = record;
  const inside = (x,y,[l,t,r,b]) => x >= l && x < r && y >= t && y < b;
  const canvas = [0,0,w,h];
  if (kind === 'box') {
    const flat = view(box, ccw ?? 0);
    const dx = (w-flat.width)/2, dy = (h-flat.height)/2;
    return {
      inverse(u,v) {
        const p = flat.inverse(u-dx,v-dy);
        return inside(u,v,canvas) && inside(...p,box) ? p : null;
      },
      forward(x,y) {
        const [u,v] = flat.forward(x,y);
        return inside(x,y,box) && inside(u+dx,v+dy,canvas) ? [u+dx,v+dy] : null;
      }
    };
  }
  if (kind !== 'ring' || ![0,180].includes(ccw ?? 0) || !(w>2*o)) {
    throw Error('Unsupported orientation map');
  }
  const {arc} = record;
  const strip = arc ? [0,0,arc.width,arc.height] : canvas;
  const flip = (u,v) => ccw === 180 ? [w-u,h-v] : [u,v];
  const turn = 2*Math.PI;
  return {
    inverse(u,v) {
      if (!inside(u,v,strip)) return null;
      if (arc) u += arc.u_offset;
      const [a,b] = flip(u,v);
      const q = turn*(a-o)/(w-2*o), d = radius+h/2-b;
      return d > 0 ? [cx+d*Math.sin(q),cy-d*Math.cos(q)] : null;
    },
    forward(x,y) {
      const d = Math.hypot(x-cx,y-cy);
      const fraction = ((Math.atan2(x-cx,cy-y)/turn)+1)%1;
      const p = flip(o + fraction*(w-2*o), radius+h/2-d);
      if (arc) {
        // Choose the copy nearest the centre when the two flanks overlap.
        p[0] -= arc.u_offset;
        p[0] += arc.period*Math.round((arc.width/2-p[0])/arc.period);
      }
      return d > 0 && inside(...p,strip) ? p : null;
    }
  };
}

if (typeof module !== 'undefined') module.exports.storedView = storedView;

// Intersect the convex selection with wedges of at most 90 degrees.
// Within each wedge the range of distances is a single interval.
// Use the estimated written band only, excluding radial/flank context.
function ringHit(polygon, ring) {
  const {cx,cy,radius,halfheight,arc} = ring;
  const points = polygon.map(([x,y]) => [x-cx,y-cy]);
  const end = arc?.end_deg ?? 360;
  for (let start=arc?.start_deg ?? 0; start<end; start+=90) {
    let wedge = points;
    for (const [deg,sign] of [[start,1],[Math.min(start+90,end),-1]]) {
      const t = deg*Math.PI/180;
      const side = ([x,y]) => sign*(x*Math.cos(t)+y*Math.sin(t));
      const out = [];
      let a = wedge.at(-1);
      for (const b of wedge) {
        const da = side(a), db = side(b);
        if ((da>=0)!==(db>=0)) out.push(a.map((x,i) => x+(b[i]-x)*da/(da-db)));
        if (db>=0) out.push(b);
        a = b;
      }
      wedge = out;
    }
    if (area(wedge)<1e-7) continue;
    let near = Infinity, far = 0, a = wedge.at(-1);
    for (const b of wedge) {
      const x = b[0]-a[0], y = b[1]-a[1];
      const u = Math.max(0,Math.min(1,-(a[0]*x+a[1]*y)/(x*x+y*y || 1)));
      near = Math.min(near,Math.hypot(a[0]+x*u,a[1]+y*u));
      far = Math.max(far,Math.hypot(...b));
      a = b;
    }
    if (near<radius+halfheight && far>radius-halfheight) return true;
  }
  return false;
}

// A single spiral row can fold back over another. Return all strip pixels
// sampling the same source pixel rather than choosing an arbitrary inverse.
function spiralMap({columns,height,width}) {
  function inverse(u,v) {
    if (!(u>=0 && u<width && v>=0 && v<height)) return null;
    const [x,y,vx,vy] = columns[Math.floor(u)];
    const j = Math.floor(v)+.5-height/2;
    return [x+j*vx,y+j*vy];
  }
  function forward(x,y) {
    const points = [];
    const px = Math.floor(x), py = Math.floor(y);
    columns.forEach(([a,b,vx,vy],i) => {
      const t = ((px+.5-a)*vx+(py+.5-b)*vy)/(vx*vx+vy*vy);
      if (Math.abs(t)>height/2+1 || Math.hypot(a+t*vx-px-.5,b+t*vy-py-.5)>1) return;
      const center = Math.floor(height/2+t);
      for (let j=center-1; j<=center+1; j++) {
        const p = inverse(i,j);
        if (p && Math.floor(p[0])===px && Math.floor(p[1])===py) points.push([i+.5,j+.5]);
      }
    });
    return points;
  }
  return {inverse,forward};
}
if (typeof module !== 'undefined') Object.assign(module.exports,{ringHit,spiralMap});

// Secondary clipped projections. Discard all samples in white padding.
function clippedMap({box:[l,t,r,b],cx,cy,start,end,outer,width,height}) {
  const valid = (u,v,x,y) => u>=0 && v>=0 && u<width && v<height && x>=l && x<r && y>=t && y<b;
  return {
    inverse(u,v) {
      const q = (start+u*(end-start)/width)*Math.PI/180, d = outer-v;
      const x = cx+d*Math.sin(q), y = cy-d*Math.cos(q);
      return valid(u,v,x,y) ? [x,y] : null;
    },
    forward(x,y) {
      const q = (Math.atan2(x-cx,cy-y)*180/Math.PI+360)%360;
      const u = (q-start)*width/(end-start), v = outer-Math.hypot(x-cx,y-cy);
      return valid(u,v,x,y) ? [u,v] : null;
    }
  };
}
