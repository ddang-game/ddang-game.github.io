# d24.py에서 d25.py를 만드는 변환(샌드박스에서 쓴 것). python3 mk25.py
s=open('d24.py').read()
s=s.replace('"""24일차 영상(23일차 결과)','"""25일차 영상(24일차 결과)')
s=s.replace("NS = 9","NS = 8")
s=s.replace("CIN, COUT = (284, 214), (214, 284)","FOUR = [o for o in RANK if len(LAND[o]) >= 2000 and len(PLAND[o]) < 2000]")
a=s.index('CAPS = ['); b=s.index('def grown(')
caps='''DECTXT = {'top': ("이번에는 어제 가장 많이 늘린 땅 주인이 정했어!", "Picked by yesterday's biggest grower, @%s!" % DECIDER), 'op': ("이번에는 운영자가 정했어!", "This time the host picked it!")}[TM['who']]
CAPS = [
    [("땅따먹기 할 사람?", "Who wants to play Land Grab?", 0), ("처음 온 사람은 1부터 %d까지, 숫자 하나만 써줘!" % S, "New here? Just comment one number, 1 to %d!" % S, TM['s0b'])],
    [("%d일차 결과! 다들 %s%s 넓혔어." % (DAY, DIRS[PDIR][0], DJ), "Day %d results: everyone pushed %s." % (DAY, DIRS[PDIR][2]), 0), ("1등은 %s칸이야!" % format(TOP, ','), "First place has %s squares!" % format(TOP, ','), TM['s1b'])],
    [("한 번에 %d명이 2,000칸을 넘었어." % len(FOUR), "%d players passed 2,000 squares at once." % len(FOUR), 0), ("3등, 4등, 5등은 딱 %d칸 차이야!" % (len(LAND[RANK[2]]) - len(LAND[RANK[4]])), "#3, #4 and #5 are just %d squares apart!" % (len(LAND[RANK[2]]) - len(LAND[RANK[4]])), TM['c1'])],
    [("이 땅은 하루에 %d칸을 늘려서 %d등에서 %d등이 됐어." % (gained(SI), rk(SI, PRANK), rk(SI)), "This land grew %d squares in a day, from #%d to #%d." % (gained(SI), rk(SI, PRANK), rk(SI)), 0), ("가위 패치도 받았어!", "It also earned the Cutter badge!", TM['c3'])],
    [("이 땅은 %d칸을 따먹고," % gain(BB), "This land took %d squares" % gain(BB), 0), ("%d등에서 %d등이 됐어!" % (rk(BB, PRANK), rk(BB)), "and climbed from #%d to #%d!" % (rk(BB, PRANK), rk(BB)), TM['c4'])],
    [("어제 %d등은 숫자를 안 적은 날 %d칸을 따먹혀서," % (rk(SE, PRANK), lostby(SE)), "Yesterday's #%d skipped a day, lost %d squares" % (rk(SE, PRANK), lostby(SE)), 0), ("%d등이 됐어." % rk(SE), "and fell to #%d." % rk(SE), TM['c5'])],
    [("오늘 방향은 %s이야!" % DKO2, "Today's direction: %s!" % DEN, 0), (DECTXT[0], DECTXT[1], TM['dc'])],
    [("땅이 있는 사람은 1부터 10까지!", "Have land? Comment 1 to 10!", 0), ("그리고 팔로우해야 땅이 유지돼!", "And follow us to keep your land!", TM['ob'])],
]

'''
s=s[:a]+caps+s[b:]
s=s.replace("'3,000칸 돌파, %s칸!' % format(TOP, ',')","'%s칸!' % format(TOP, ',')")
a=s.index('def s2(t):'); b=s.index('def s4(t):')
sc='''def s2(t):
    img = new_frame(); d = ImageDraw.Draw(img)
    T2 = LEAD + TM['c1']
    if t < T2: jheader(d, '지주 2,000 · Landlord 2,000', '한 번에 %d명!' % len(FOUR), 0.0, t)
    else: jheader(d, '초접전 · Neck and neck', '3, 4, 5등이 %d칸 차이' % (len(LAND[RANK[2]]) - len(LAND[RANK[4]])), T2, t)
    cells = {p: mix(c, EMPTY, 0.6) for p, c in CELLS.items()}
    show = FOUR if t < T2 else RANK[2:5]
    for o in show:
        for c in LAND[o]: cells[c] = color_of(o)
    draw_map(img, WV, cells, show_special=False)
    for j, o in enumerate(RANK[2:6]):
        if o not in show: continue
        kk = prog(t, 0.5 + 0.25 * j, 0.8 + 0.25 * j) if t < T2 else 1
        tag(d, MAP_X + 30, MAP_Y + MAP_S - 60 - 62 * (3 - j), '%d등 @%s  %s칸' % (rk(o), NAME[o], format(len(LAND[o]), ',')), kk, 1, F('Bold', 36), fill=INK)
    below(d, t, 1.0, '2,000칸을 넘으면 지주 2,000', 'Pass 2,000 squares for the Landlord 2,000 badge')
    return img

def s3(t):
    bx = [(took(SI, ZZ), '@%s 땅 %d칸' % (NAME[ZZ], len(took(SI, ZZ))), -1)]
    return eat(t, SI, ('오늘의 최다 · Biggest gain', '하루에 +%d칸!' % gained(SI)), ('가위 패치 · Cutter badge', '땅을 갈라서 가위 패치!'), LEAD + TM['c3'], 190, LAND[SI], SI, bx, ('갈라진 작은 조각 40칸도 받았어', 'It also got the 40-square piece it cut off'))

def s3b(t):
    bx = [(took(BB, TX), '2등 @%s 땅 %d칸' % (NAME[TX], len(took(BB, TX))), -1)]
    return eat(t, BB, ('상승 · Climber', '%d칸을 따먹었어!' % gain(BB)), ('순위 · Rank', '%d등에서 %d등!' % (rk(BB, PRANK), rk(BB))), LEAD + TM['c4'], 190, LAND[BB], BB, bx, ('@%s 는 %d칸, 지주 600' % (NAME[BAE], len(LAND[BAE])), '@%s reached %d squares: Landlord 600' % (NAME[BAE], len(LAND[BAE]))))

def s3k(t):
    return eat(t, None, ("어제 %d등 · Yesterday's #%d" % (rk(SE, PRANK), rk(SE, PRANK)), '%d칸을 따먹혔어!' % lostby(SE)), ('순위 · Rank', '%d등에서 %d등' % (rk(SE, PRANK), rk(SE))), LEAD + TM['c5'], 170, PLAND[SE], SE, [], ('숫자를 안 적으면 땅을 못 지켜', 'Skip a day and you can lose your land'))

'''
s=s[:a]+sc+s[b:]
s=s.replace("pill(d, W / 2, MAP_Y + 100, '이번에는 운영자가 정했어!', INK","pill(d, W / 2, MAP_Y + 100, ('@%s 가 정했어!' % DECIDER) if TM['who'] == 'top' else '이번에는 운영자가 정했어!', INK")
s=s.replace("SC = [s0, s1, s2, s3, s3t, s3k, s3a, s4, s5]","SC = [s0, s1, s2, s3, s3b, s3k, s4, s5]")
a=s.index("        print(json.dumps({'dur'"); b=s.index("    elif sys.argv[1] == 'preview'")
s=s[:a]+"        print(json.dumps({'dur': DUR, 'lead': LEAD, 'nlen': NLEN, 'total': sum(DUR), 'top': TOP, 'four': [NAME[o] for o in FOUR], 'gap': len(LAND[RANK[2]]) - len(LAND[RANK[4]]), 'si': [gained(SI), rk(SI, PRANK), rk(SI), len(took(SI, ZZ))], 'bb': [gain(BB), rk(BB, PRANK), rk(BB), len(took(BB, TX))], 'se': [lostby(SE), rk(SE, PRANK), rk(SE)], 'bae': len(LAND[BAE])}, ensure_ascii=False))\n"+s[b:]
a=s.index("        picks = ["); b=s.index("        sheet = Image.new")
s=s[:a]+"        picks = [(1, NLEN[1]), (2, 1.5), (2, NLEN[2]), (3, NLEN[3]), (4, NLEN[4]), (5, NLEN[5]), (6, NLEN[6]), (7, NLEN[7])]\n"+s[b:]
open('d25.py','w').write(s)
