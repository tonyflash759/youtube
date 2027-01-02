def clop(a,g=.4): noise(a,.07,500,1800,g,40);noise(a+.13,.07,700,2200,g*.8,40)
def neigh(a,d=.9,g=.3): x=t(d);f=np.interp(x,[0,.2,d],[700,1150,520])+60*np.sin(2*np.pi*13*x);add(lpf(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),3000)*np.sin(np.pi*x/d)**.7*(.7+.3*np.sin(2*np.pi*13*x)),a,g)
clop(.05);clop(.4);noise(.5,.7,900,3500,.25,2);horn(3.95,.75,.45);neigh(4.15,.7,.3);add(boom(),4.86,1);add(thunk(),4.86,.9);neigh(5.3,.7,.22);ding(6.5);ding(7.3);ding(8.7);[clop(10.2+i*.45,.25) for i in range(5)];ding(10.25);ding(11.4);ding(12.85);[clop(12.9+i*.5,.2) for i in range(9)];ding(14.7);ding(16.6);yay(18.05);neigh(18.6,.8,.22)
add(beep(880,.07),1.78,.25);add(beep(880,.07),2.62,.25);add(click(),3.5,.6)
