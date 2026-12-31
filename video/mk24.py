# d23.py에서 d24.py를 만드는 변환(샌드박스에서 그대로 쓴 것). python3 mk24.py
s=open('d23.py').read()
s=s.replace('"""23일차 영상(22일차 결과)','"""24일차 영상(23일차 결과)')
s=s.replace("NS = 10","NS = 9")
s=s.replace("NEWS = [ID['1im1and27']]","NEWS = [ID['zkxvrn'], ID['e_miinnn_e']]\nCIN, COUT = (284, 214), (214, 284)")
a=s.index('CAPS = ['); b=s.index('def grown(')
caps='''CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 처음으로 3,000칸을 넘었어!", "First place passed 3,000 squares for the first time!", TM['s1b'])],
    [("새 참가자가 두 명 들어왔어!", "Two new players joined!", 0), ("땅 주인은 이제 %d명이야." % len(LAND), "That makes %d landowners." % len(LAND), TM['c1'])],
    [("이 땅은 딱 한 칸만 넓혀서 동굴에 도착했어.", "This land grew just one square and reached a cave.", 0), ("반대편 동굴로 땅이 이어졌어!", "Now it continues from the cave on the other side!", TM['c3'])],
    [("이 땅은 2,000칸을 넘어서,", "This land passed 2,000 squares", 0), ("지주 2,000 패치를 받았어!", "and earned the Landlord 2,000 badge!", TM['c4'])],
    [("어제 %d등은 숫자를 안 적은 날 %d칸을 따먹혀서," % (rk(KY, PRANK), lostby(KY)), "Yesterday's #%d skipped a day, lost %d squares" % (rk(KY, PRANK), lostby(KY)), 0), ("%d등이 됐어." % rk(KY), "and fell to #%d." % rk(KY), TM['c5'])],
    [("이 땅은 %d칸을 따먹고," % gain(AR), "This land took %d squares" % gain(AR), 0), ("%d등에서 %d등이 됐어!" % (rk(AR, PRANK), rk(AR)), "and climbed from #%d to #%d!" % (rk(AR, PRANK), rk(AR)), TM['c6'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), ("이번에는 운영자가 정했어!", "This time the host picked it!", TM['dc'])],
    [("땅이 있는 사람은 1부터 10까지!", "Have land? Comment 1 to 10!", 0), ("그리고 팔로우해야 땅이 유지돼!", "And follow us to keep your land!", TM['ob'])],
]

'''
s=s[:a]+caps+s[b:]
s=s.replace("jheader(d, '지금 1등 · First place', '%s칸!' % format(TOP, ','), T2, t)","jheader(d, '지금 1등 · First place', '3,000칸 돌파, %s칸!' % format(TOP, ','), T2, t)")
s=s.replace("'한 명이 들어왔어!'","'두 명이 들어왔어!'")
s=s.replace("ty = cy + {'1esxnoo': 66","ty = cy + {'zkxvrn': 66, 'e_miinnn_e': -66, '1esxnoo': 66")
a=s.index('def s3(t):'); b=s.index('def s4(t):')
sc='''def s3(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c3']
    if t < T2: jheader(d, '동굴 발동 · Cave', '한 칸으로 동굴 도착!', 0.0, t)
    else: jheader(d, '동굴 발동 · Cave', '반대편으로 이어졌어!', T2, t)
    v = lerp_view(WV, zoom_to([CIN, COUT, (200, 200), (300, 300)], 130), ease(prog(t, 0.05, 0.8)))
    cells = {p: mix(c, EMPTY, 0.55) for p, c in CELLS.items()}
    for c in LAND[BB]: cells[c] = color_of(BB)
    draw_map(img, v, cells, show_special=False)
    for j, (c, lab, t0) in enumerate(((CIN, '동굴 입구', 0.9), (COUT, '반대편 동굴', T2))):
        kk = prog(t, t0, t0 + 0.35)
        if kk <= 0: continue
        cx, cy = v.px(c[0] + 0.5, c[1] + 0.5); r = 30 + 9 * math.sin(t * 7 + j)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK, width=8)
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=INK)
        tag(d, clamp(cx - 110, MAP_X + 20, MAP_X + MAP_S - 300), cy + (-70 if j == 0 else 70), lab, kk, 1, F('Bold', 36), fill=ACCENT)
    k2 = prog(t, T2 - 0.5, T2 + 0.2)
    if k2 > 0:
        a_ = v.px(CIN[0] + 0.5, CIN[1] + 0.5); b_ = v.px(COUT[0] + 0.5, COUT[1] + 0.5); e = ease(k2)
        for q in range(0, int(40 * e)):
            f = q / 40.0
            if q % 2 == 0: d.ellipse((a_[0] + (b_[0] - a_[0]) * f - 6, a_[1] + (b_[1] - a_[1]) * f - 6, a_[0] + (b_[0] - a_[0]) * f + 6, a_[1] + (b_[1] - a_[1]) * f + 6), fill=INK)
    tag(d, MAP_X + 30, MAP_Y + 70, '@%s  숫자 1' % NAME[BB], prog(t, 0.5, 0.8), 1, F('Bold', 38))
    below(d, t, 1.2, '동굴에 딱 도착하면 반대편으로 이어져', 'Land exactly on a cave and you come out the other side')
    return img

def s3t(t):
    return eat(t, TX, ('지주 패치 · Landlord badge', '2,000칸 돌파!'), ('지주 패치 · Landlord badge', '지주 2,000!'), LEAD + TM['c4'], 170, LAND[TX], TX, [], ('@%s 는 %d칸, 지주 300' % (NAME[BAE], len(LAND[BAE])), '@%s reached %d squares: Landlord 300' % (NAME[BAE], len(LAND[BAE]))))

def s3k(t):
    return eat(t, None, ("어제 %d등 · Yesterday's #%d" % (rk(KY, PRANK), rk(KY, PRANK)), '%d칸을 따먹혔어!' % lostby(KY)), ('순위 · Rank', '%d등에서 %d등' % (rk(KY, PRANK), rk(KY))), LEAD + TM['c5'], 170, PLAND[KY], KY, [], ('@%s 은 15일 연속 참가가 끊겼어' % NAME[JG], '@%s ended a 15-day streak' % NAME[JG]))

def s3a(t):
    bx = [(took(AR, SP), '@%s 땅 %d칸' % (NAME[SP], len(took(AR, SP))), -1)]
    return eat(t, AR, ('상승 · Climber', '%d칸을 따먹었어!' % gain(AR)), ('순위 · Rank', '%d등에서 %d등!' % (rk(AR, PRANK), rk(AR))), LEAD + TM['c6'], 170, LAND[AR], AR, bx, ('겹치면 작은 땅이 따먹어', 'When lands overlap, the smaller one takes it'))

'''
s=s[:a]+sc+s[b:]
s=s.replace("SC = [s0, s1, s2, s3, s3j, s3se, s3bb, s3bae, s4, s5]","SC = [s0, s1, s2, s3, s3t, s3k, s3a, s4, s5]")
a=s.index("        print(json.dumps({'dur'"); b=s.index("    elif sys.argv[1] == 'preview'")
s=s[:a]+"        print(json.dumps({'dur': DUR, 'lead': LEAD, 'nlen': NLEN, 'total': sum(DUR), 'top': TOP, 'tx': len(LAND[TX]), 'ky': [lostby(KY), rk(KY, PRANK), rk(KY)], 'ar': [gain(AR), rk(AR, PRANK), rk(AR), len(took(AR, SP))], 'owners': len(LAND), 'bae': len(LAND[BAE])}, ensure_ascii=False))\n"+s[b:]
a=s.index("        picks = ["); b=s.index("        sheet = Image.new")
s=s[:a]+"        picks = [(1, NLEN[1]), (2, NLEN[2]), (3, 1.6), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5]), (6, NLEN[6]), (7, NLEN[7])]\n"+s[b:]
open('d24.py','w').write(s)
