def boing(a,g=.35): x=t(.3);f=180+160*np.exp(-x*9);add(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*9),a,g)
[boing(.1+i*.42) for i in range(4)];rumble(3.76,5.9,.35);yay(3.95);add(whoosh(.4),4.95,.6);[add(click(),4.95+i*.13,.5) for i in range(7)];noise(5.95,.8,900,3800,.45,2);add(boom(),5.99,.5);[boing(7.1+i*.4,.25) for i in range(5)];ding(8.1);ding(9.65);ding(10.55);ding(11.95);add(whoosh(.3),14.25,.7);yay(14.32);ding(15.3);[boing(15.3+i*.35,.2) for i in range(3)];ding(17.35)
add(beep(880,.07),2.19,.25);add(beep(880,.07),3.02,.25);add(click(),3.45,.6)
