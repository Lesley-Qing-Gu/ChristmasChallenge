// Lesley's room, built from simple shapes. Units are metres; the camera of the photo sits at the origin looking down -z.
export const ROOM={XL:-1.5,XR:1.62,ZB:-3.58,ZF:-0.6,H:2.6};

export function buildRoom(THREE){
  const g=new THREE.Group();g.name='room';
  const {XL,XR,ZB,ZF,H}=ROOM;
  let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return (seed-1)/2147483646;};
  const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.85,...o});
  let P=g;const L=new THREE.Group(),R=new THREE.Group();g.add(L,R);g.userData.walls={L,R};
  const add=(geo,mat,x,y,z,o={})=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);
    m.rotation.set(o.rx||0,o.ry||0,o.rz||0);m.castShadow=o.cast!==false;m.receiveShadow=true;(o.parent||P).add(m);return m;};
  const box=(x0,x1,y0,y1,z0,z1,mat,o)=>add(new THREE.BoxGeometry(Math.abs(x1-x0),Math.abs(y1-y0),Math.abs(z1-z0)),mat,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,o);
  const cyl=(x,y0,y1,z,r,mat,seg=16,r2)=>add(new THREE.CylinderGeometry(r2??r,r,y1-y0,seg),mat,x,(y0+y1)/2,z);

  const white=M(0xf4f2ee,{roughness:.6}),wall=M(0xeadfce,{side:THREE.FrontSide}),dark=M(0x26282e,{roughness:.5});

  // floor: light oak planks
  {const c=document.createElement('canvas');c.width=512;c.height=512;const x=c.getContext('2d');
   x.fillStyle='#cdb8a0';x.fillRect(0,0,512,512);
   for(let i=0;i<8;i++){const y=i*64;x.fillStyle=`hsl(30,${22+rnd()*8}%,${70+rnd()*6}%)`;x.fillRect(0,y+1,512,62);
     x.fillStyle='rgba(90,60,40,.18)';x.fillRect(0,y,512,1.5);const cut=rnd()*512;x.fillRect(cut,y,1.5,64);
     x.strokeStyle='rgba(120,85,55,.07)';for(let k=0;k<6;k++){x.beginPath();x.moveTo(0,y+8+k*9);x.bezierCurveTo(170,y+4+k*9+rnd()*8,340,y+12+k*9,512,y+8+k*9);x.stroke();}}
   const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(2.2,2.6);t.colorSpace=THREE.SRGBColorSpace;
   const f=add(new THREE.PlaneGeometry(XR-XL,ZF-ZB),M(0xffffff,{map:t,roughness:.7}),(XL+XR)/2,0,(ZB+ZF)/2,{rx:-Math.PI/2,cast:false});f.name='roomFloor';}

  // walls face inward, so from outside they vanish (dollhouse view)
  add(new THREE.PlaneGeometry(XR-XL,H),wall,(XL+XR)/2,H/2,ZB,{cast:false});
  P=L;add(new THREE.PlaneGeometry(ZF-ZB,H),wall,XL,H/2,(ZB+ZF)/2,{ry:Math.PI/2,cast:false});
  P=R;add(new THREE.PlaneGeometry(ZF-ZB,H),wall,XR,H/2,(ZB+ZF)/2,{ry:-Math.PI/2,cast:false});P=g;
  box(XL,XR,0,0.07,ZB,ZB+0.015,white,{cast:false});

  // window on the left wall, radiator and sill below it
  P=L;
  const frame=M(0x3a3e44,{roughness:.5});
  add(new THREE.PlaneGeometry(2.5,1.85),new THREE.MeshBasicMaterial({color:0xe6ebef}),XL+0.012,1.47,-1.95,{ry:Math.PI/2,cast:false});
  for(let i=0;i<9;i++)box(XL+0.015,XL+0.02,0.6,1.05,-0.8-i*0.29,-0.82-i*0.29,M(0x7a5a45),{cast:false}); // balcony railing outside
  box(XL+0.015,XL+0.02,1.05,1.09,-0.7,-3.2,M(0x7a5a45),{cast:false});
  for(const [y0,y1] of [[0.52,0.56],[2.38,2.42]])box(XL,XL+0.07,y0,y1,-0.7,-3.2,frame);
  for(const z of [-0.7,-1.95,-3.2])box(XL,XL+0.07,0.52,2.42,z-0.03,z+0.03,frame);
  box(XL,XL+0.24,0.49,0.52,-0.65,-3.25,white);
  for(let i=0;i<46;i++)box(XL+0.05,XL+0.12,0.14,0.46,-0.9-i*0.043,-0.925-i*0.043,white);
  box(XL+0.02,XL+0.16,0.42,1.5,-3.3,-3.55,M(0x2b3550)); // dark curtain by the window

  // curtains along the right wall
  P=R;
  const curtain=M(0xece2d5,{roughness:.95});
  {const len=-0.7-ZB-0.04,cg=new THREE.PlaneGeometry(len,2.45,180,1),pa=cg.attributes.position;
   for(let i=0;i<pa.count;i++){const u=pa.getX(i);pa.setZ(i,0.035*Math.sin(u*68)+0.01*Math.sin(u*23));}cg.computeVertexNormals();
   curtain.side=THREE.DoubleSide;add(cg,curtain,XR-0.07,1.27,ZB+0.04+len/2,{ry:-Math.PI/2});}

  P=g;
  // drawer unit + desk
  box(-0.96,-0.5,0,0.73,-2.95,-3.56,white);
  for(const y of [0.2,0.38,0.56])box(-0.95,-0.51,y,y+0.008,-2.948,-2.94,M(0xc9c6c0),{cast:false});
  box(-0.96,0.68,0.73,0.765,-2.98,-3.58,white);
  for(const z of [-3.02,-3.53])cyl(0.63,0,0.73,z,0.022,white);
  // monitor, lamp, bowl, speaker, mouse pad, desk plant
  box(-0.25,0.43,1.09,1.49,-3.42,-3.45,dark);box(-0.24,0.42,1.1,1.48,-3.419,-3.418,M(0x111318,{roughness:.2}),{cast:false});
  box(0.07,0.11,0.765,1.15,-3.47,-3.5,dark);box(-0.02,0.2,0.765,0.775,-3.36,-3.52,dark);
  cyl(0.64,0.765,1.06,-3.4,0.012,M(0xd8d8d8,{metalness:.6,roughness:.3}));
  add(new THREE.SphereGeometry(0.11,24,12,0,Math.PI*2,0,Math.PI/2),M(0xf6f1e6,{emissive:0xffd9a0,emissiveIntensity:.35}),0.64,1.04,-3.4);
  add(new THREE.SphereGeometry(0.03,12,8),M(0xd84b3b),0.64,1.17,-3.4);
  add(new THREE.CylinderGeometry(0.11,0.07,0.06,24),M(0xf3efe6),0.26,0.795,-3.2);
  cyl(0.42,0.765,0.97,-3.47,0.05,M(0xb9b8b4));
  box(-0.4,-0.05,0.765,0.77,-3.05,-3.3,M(0x5c5f63),{cast:false});
  box(0.45,0.9,0.765,0.775,-3.12,-3.28,M(0x2a2c33));
  box(-0.02,0.3,0.765,0.83,-3.38,-3.56,M(0xd8c19c)); // little wooden box

  // desk chair (seat, backrest, column, star base)
  const navy=M(0x2c3550,{roughness:.7});
  {const seat=add(new THREE.CylinderGeometry(0.25,0.24,0.07,28),M(0x4a4d56,{roughness:.95}),-0.29,0.5,-2.66);seat.scale.set(1,1,1.05);
   const back=add(new THREE.CylinderGeometry(0.2,0.2,0.05,28),navy,-0.6,0.8,-2.68,{rz:Math.PI/2-0.15});back.scale.set(1,1,1.1);
   box(-0.56,-0.29,0.43,0.46,-2.65,-2.71,navy);box(-0.585,-0.545,0.43,0.68,-2.65,-2.71,navy);}
  cyl(-0.29,0.1,0.45,-2.66,0.025,navy);
  for(let i=0;i<4;i++){const a=i*Math.PI/2+0.5;const l=new THREE.Group();l.position.set(-0.29,0.08,-2.66);l.rotation.y=a;g.add(l);
    add(new THREE.BoxGeometry(0.03,0.025,0.3),navy,0,-0.02,0.15,{rx:0.18,parent:l});}

  // three-legged stool
  {const sh=new THREE.Shape(),pts=[[-0.2,-0.12],[0.22,-0.1],[0.0,0.17]],r=0.06;
   for(let i=0;i<3;i++){const a=pts[i],b=pts[(i+1)%3],c=pts[(i+2)%3];
     const p1=[b[0]+(a[0]-b[0])*r/Math.hypot(a[0]-b[0],a[1]-b[1]),b[1]+(a[1]-b[1])*r/Math.hypot(a[0]-b[0],a[1]-b[1])];
     const p2=[b[0]+(c[0]-b[0])*r/Math.hypot(c[0]-b[0],c[1]-b[1]),b[1]+(c[1]-b[1])*r/Math.hypot(c[0]-b[0],c[1]-b[1])];
     if(i===0)sh.moveTo(...p1);else sh.lineTo(...p1);sh.quadraticCurveTo(b[0],b[1],...p2);}
   const sg=new THREE.ExtrudeGeometry(sh,{depth:0.03,bevelEnabled:true,bevelSize:0.008,bevelThickness:0.008,bevelSegments:2});
   add(sg,white,0.36,0.43,-2.31,{rx:-Math.PI/2});
   const cx=0.367,cz=-2.293;
   for(const [x,z] of [[0.16,-2.19],[0.58,-2.21],[0.36,-2.48]]){const lx=x+(cx-x)*0.24,lz=z+(cz-z)*0.24;
     const l=add(new THREE.CylinderGeometry(0.02,0.018,0.43,12),white,lx,0.215,lz);l.rotation.x=(lz-cz)*0.35;l.rotation.z=-(lx-cx)*0.35;}}

  // bent-wood armchair: floor runner curls up into the armrest, cushion hangs on a curved rail
  {const o=M(0xe0672e,{roughness:.55}),cu=M(0xb79f7a,{roughness:1});
   const tube=(x,pts,r=0.022)=>add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([z,y])=>new THREE.Vector3(x,y,z))),64,r,8),o,0,0,0);
   const slab=(x0,x1,[za,ya],[zb,yb],t,mat,off=0)=>{const dz=zb-za,dy=yb-ya,l=Math.hypot(dz,dy),nz=dy/l,ny=-dz/l;
     return add(new THREE.BoxGeometry(x1-x0,t,l),mat,(x0+x1)/2,(ya+yb)/2+ny*(t/2+off),(za+zb)/2+nz*(t/2+off),{rx:Math.atan2(-dy,dz)+Math.PI});};
   for(const x of [0.72,1.44]){
     tube(x,[[-3.3,0.02],[-2.72,0.02],[-2.63,0.13],[-2.65,0.33],[-2.75,0.47],[-2.98,0.51],[-3.18,0.46]]);
     tube(x,[[-2.7,0.36],[-2.95,0.33],[-3.14,0.32],[-3.28,0.6],[-3.44,1.02]],0.018);
     tube(x,[[-3.3,0.02],[-3.24,0.14],[-3.15,0.3]],0.02);}
   box(0.72,1.44,0.0,0.035,-2.7,-2.74,o);box(0.72,1.44,0.0,0.035,-3.26,-3.3,o);box(0.72,1.44,0.99,1.03,-3.42,-3.46,o);
   slab(0.74,1.42,[-2.68,0.37],[-3.12,0.32],0.08,cu,0.012);
   slab(0.74,1.42,[-3.12,0.32],[-3.44,1.02],0.07,cu,0.012);
   slab(0.97,1.15,[-3.13,0.5],[-3.44,1.05],0.012,M(0x1d2230),0.09);       // black scarf over the back
   add(new THREE.BoxGeometry(0.2,0.13,0.2),M(0x9a6a2e),0.87,0.5,-2.92,{rx:-0.12});}

  // rolling plant cart with purple grow light
  {const w=M(0xebe8e3,{roughness:.6});
   const X0=-1.3,X1=-0.84,Z0=-2.2,Z1=-2.58;
   for(const [x,z] of [[X0,Z0],[X1,Z0],[X0,Z1],[X1,Z1]])cyl(x,0.05,0.8,z,0.011,w);
   for(const [x,z] of [[X0,Z0],[X1,Z0],[X0,Z1],[X1,Z1]])add(new THREE.SphereGeometry(0.025,10,8),M(0x999999),x,0.025,z);
   for(const y of [0.1,0.42,0.74]){box(X0,X1,y,y+0.012,Z0,Z1,w);
     box(X0,X1,y,y+0.09,Z0,Z0-0.01,w);box(X0,X1,y,y+0.09,Z1+0.01,Z1,w);box(X0,X0+0.01,y,y+0.09,Z0,Z1,w);box(X1-0.01,X1,y,y+0.09,Z0,Z1,w);}
   box(X0+0.04,X1-0.04,0.725,0.735,Z0-0.06,Z1+0.06,new THREE.MeshBasicMaterial({color:0xff4dff}),{cast:false});}

  // plants
  const leafGeo=(w,l)=>{const s=new THREE.Shape();s.moveTo(0,0);s.quadraticCurveTo(w,l*0.45,0,l);s.quadraticCurveTo(-w,l*0.45,0,0);return new THREE.ShapeGeometry(s,6);};
  const plant=(x,y,z,potR,potH,potC,leafC,n,size,spread=0.9)=>{
    cyl(x,y,y+potH,z,potR*0.8,M(potC),16,potR);
    const top=y+potH;
    for(let i=0;i<n;i++){const p=new THREE.Group();p.position.set(x,top,z);p.rotation.y=rnd()*Math.PI*2;P.add(p);
      const l=size*(0.6+rnd()*0.6);const lm=add(leafGeo(l*0.32,l),M(leafC[i%leafC.length],{side:THREE.DoubleSide,roughness:.7}),0,0,0,{parent:p});
      lm.rotation.x=-(0.15+rnd()*spread);}};
  plant(-0.73,0.765,-3.28,0.15,0.2,0xc6714c,[0x2f6b3a,0x3d7d45],9,0.62,0.7);           // monstera on the drawer unit
  for(let i=0;i<7;i++)add(new THREE.SphereGeometry(0.035,10,8),M(0xf4f1cf,{emissive:0x2a2a10}),-0.58+Math.sin(i)*0.08,1.25+i*0.035,-3.15+Math.cos(i*1.7)*0.06); // orchid
  plant(-0.12,0.765,-3.38,0.06,0.09,0x9a9a96,[0x5d8a4a],10,0.2,1.2);                     // spiky desk plant
  plant(-1.18,0.755,-2.3,0.07,0.09,0x4a4240,[0x2f6b3a,0xc0457a],8,0.3);                    // cart, top
  plant(-0.95,0.755,-2.47,0.065,0.08,0x8a5a3c,[0x3f7d3f,0x6aa055],8,0.32);
  plant(-1.07,0.435,-2.39,0.11,0.1,0x2c2a28,[0x3d7547,0xb04a77],10,0.24,1.1);              // cart, middle
  plant(-1.1,0.115,-2.38,0.08,0.09,0xd9d4cc,[0x6f9a4c],12,0.15,1.3);                       // cart, bottom
  P=L;plant(-1.32,0.53,-1.2,0.05,0.12,0x8fa88f,[0x55804c],5,0.14);P=g;                   // windowsill
  return g;
}
// hide a side wall (and what hangs on it) when the camera swings outside it
export function updateWalls(room,cam){const {L,R}=room.userData.walls;L.visible=cam.position.x>ROOM.XL+0.25;R.visible=cam.position.x<ROOM.XR-0.25;}
