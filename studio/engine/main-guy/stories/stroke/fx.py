def mum(a,d=1.6,g=.16): x=t(d);f=170+50*np.sin(x*13)+30*np.sin(x*29);add(lpf(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),700)*(.5+.5*np.sin(x*21)),a,g)
mum(.15);rumble(0,4.3,.15);yay(4.55);nope(5.62);ding(6.85);nope(8.3);ding(9.75);add(whoosh(.5),11.4,.5);nope(11.65);ding(12.85);ding(13.6);[add(beep(f,.1),13.85+i*.16,.2) for i,f in enumerate((1336,1209,1209))];ding(15.1);[add(click(),15.3+i*.5,.6) for i in range(6)];ding(16.45);yay(18.4);siren(19.4,20.6,.16);ding(19.55)
add(beep(880,.07),2.45,.25);add(beep(880,.07),3.33,.25);add(click(),3.85,.6)
