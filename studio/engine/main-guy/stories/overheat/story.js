const MOOD="hot",SAFE=1;const st=(s,t,h=2)=>smoke(s.cx,1.05,s.cz-1.5,t*1.3,h,0xffffff,1.4);
const SC=[[0,(t,u,e,s)=>{s.d=t*12;st(s,t,2.1);s.j=.6;pose({t,br:1,m:"o",k:1.3,hy:.1,j:.8});return()=>LK(.4,2.2,-5.8+.4*e,2.1,1.5,0,48)},t=>hook(t,"YOUR ENGINE","IS BOILING!","#fff","#ff5a2a")],
[1.53,(t,u,e,s)=>{s.d=t*8;pose({t,br:.6,m:"grit",lx:t<2.8?-.8:.8,j:.4});return()=>face(2.5-.2*e,42,0,.12)},t=>choice(t,1.55,"BLAST AC",1.78,"BLAST HEATER",2.95,0,3.5)],
[3.85,(t,u,e,s)=>{return dash(t>4.35,0,t)},t=>{big(t,4.04,"AC ON FULL","#6ad8ff",{fs:230})}],
[5.23,(t,u,e,s)=>{s.d=t*9;st(s,t*1.4,3);fire(2.5,.95,-1.5,t,.45,.7);s.j=1;pose({t,br:1,m:"o",k:1.3,pa:.5,j:1});return()=>LK(.5,2.1,-5.8+.3*e,2.1,1.6,0,48)},t=>big(t,5.5,"EVEN HOTTER!","#ff4050",{fs:220,j:7})],
[6.47,(t,u,e,s)=>dash(t<7.1,t>7.95,t),t=>t<7.67?num(1,"AC OFF",t,6.6):num(2,"HEATER ON FULL",t,7.81)],
[8.72,(t,u,e,s)=>{s.d=t*8;st(s,t,1.2);pose({t,br:-.3,m:"flat",hz:.15,sl:.35});drops(t);return()=>face(2.6-.2*e,42,0,.1)},t=>big(t,8.91,"PULLS HEAT OFF","#ff8a2a",{fs:205})],
[10.39,(t,u,e,s)=>{const k=sm(0,1,u);s.d=40+5*k;s.cx=1.7+1.9*k;s.cr=-.16*Math.sin(k*3.14);HZ.visible=t%.6<.35;st(s,t,1.1);pose({t,br:0,m:"smile"});return()=>LK(.8,2.6,-7.8,2.6,1.15,0,46)},t=>t<11.05?num(3,"PULL OVER",t,10.5):num(4,"ENGINE OFF",t,11.11)],
[12.25,(t,u,e,s)=>{RCP.visible=true;smoke(0,60.9,0,t,1.6,0xffffff,1.1);return()=>LK(.3,61.3,-5.4+.2*e,0,60.75,0,44)},t=>big(t,12.7,"DON'T OPEN THE CAP","#ff4050",{fs:170})],
[14.19,(t,u,e,s)=>{s.d=3;s.cx=2.9;hod(1.5);smoke(2.7,1.1,-1.5,t*1.6,2.6,0xffffff,1.9);SPH.visible=true;stand({t,x:1.05,z:-2.4,ry:3.0,br:1,m:"o",k:1.3,j:1,hr:V(1.0,2.5,.2),hl:V(-1.0,2.5,.2)});return()=>LK(.8,1.9,-7.0+.4*e,1.7,1.5,-.5,46)},t=>big(t,14.53,t<15.6?"HOT SPRAY!":"IT CAN BURN YOU","#ff8a2a",{fs:t<15.6?230:190,j:5})]];
