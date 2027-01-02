bark=lambda a,g=.4:[add(bp(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(t(.13),[0,.04,.13],[420,620,300]))/sr)),250,2400)*np.sin(np.pi*t(.13)/.13)**.6,a,g)]
rumble(0,7,.2);bark(.05);bark(.25);noise(.5,.5,900,3500,.22,3);bark(1.6);bark(4.5);bark(4.75);rumble(5.4,7.0,.3);bark(6.5);bark(6.7);yay(4.4);ding(7.14);noise(7.2,.5,900,3500,.18,2);ding(7.98);ding(9.3);add(click(),9.95,.9);noise(11.3,.25,900,3800,.4,2);add(boom(),11.53,1);noise(11.53,.35,500,5000,.5,6);nope(12.3);ding(13.4);bark(14.0,.3);yay(14.4)
add(beep(880,.07),2.25,.25);add(beep(880,.07),3.24,.25);add(click(),3.85,.6)
