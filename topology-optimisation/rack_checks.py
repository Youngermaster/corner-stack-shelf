"""Hand checks of the whole rack: do the boards hold the legs' tops, when does it tip, how much does a board sag."""
g = 9.81
def sag(L, W, t, kg, E=2500., creep=2.5):
    # simply supported between the legs' inner feet, uniform load; E in MPa, mm, N
    span = L - 2 * 55 * 2**.5 / 2 * 1.0 - 2 * 20       # legs reach about 60 mm in from each end
    w = kg * g / L; I = W * t**3 / 12
    d = 5 * w * span**4 / (384 * E * I); s = w * span**2 / 8 / (W * t**2 / 6)
    return span, d, d * creep, s
print('Board sag (E 2500 MPa, x2.5 for years):')
for b in ((600,300,15,15),(700,400,15,15),(800,300,15,15),(800,400,18,15),(600,300,12,15),(900,300,15,15)):
    sp, d, dl, s = sag(*b); print('  %dx%dx%d, %d kg: span %.0f  now %.1f mm  after years %.1f mm = 1/%d  bending %.2f MPa' % (*b, sp, d, dl, sp/dl, s))
print('Sway: do the two legs that lie along the push hold the board, and so the tops of the other two?')
P, h, half = 345., 180., 48.
k_leg = 50 / .46 * .4                                   # N/mm, from the push test, softened to 40 % for creep
print('  needed %.1f N/mm (all four loads / height), two legs give about %.0f N/mm' % (4*P/h, 2*k_leg))
play = 1.4
print('  lean from %.1f mm of play needs %.0f N; two legs standing on wide feet resist %.0f N before they rock' % (play, 4*P*play/h, 2*P*half/h))
print('Tipping, free-standing (depth of the feet about 298 mm for a 300 mm board):')
def tip(levels, kg, W=298., short=115., tall=195., pull=100.):
    H = short + tall*(levels-1); m = levels*(kg+1.9+.45)
    return H, m*g*W/2/H
for n in (2,3,4,5,6,8):
    print('  %d boards, %4.0f mm: tips at a pull of %3.0f N empty, %3.0f N with 5 kg on each' % (n, *tip(n,0), tip(n,5)[1]))
