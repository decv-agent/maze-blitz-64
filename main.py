import os

TAB = bytes.maketrans(b".SE#", b"1110")
VTAB = b"\x00" * 35 + b"\x03" + b"\x00" * 220


def walk(p, mark, other, d, dother, vv, W):
    cnt = 0
    cand = 0
    q = p - 1
    v = vv[q]
    if v == other:
        return 1, d + 1 + dother, 0
    if v == 0:
        cnt += 1
        cand = q
    q = p + 1
    v = vv[q]
    if v == other:
        return 1, d + 1 + dother, 0
    if v == 0:
        cnt += 1
        cand = q
    q = p - W
    v = vv[q]
    if v == other:
        return 1, d + 1 + dother, 0
    if v == 0:
        cnt += 1
        cand = q
    q = p + W
    v = vv[q]
    if v == other:
        return 1, d + 1 + dother, 0
    if v == 0:
        cnt += 1
        cand = q
    if cnt == 0:
        return -1, 0, 0
    if cnt > 1:
        return 0, p, d
    vv[cand] = mark
    dr = cand - p
    p = cand
    d += 1
    if dr == 1 or dr == -1:
        t1 = W
        t2 = -W
    else:
        t1 = 1
        t2 = -1
    while True:
        q = p + dr
        v = vv[q]
        if v == other:
            return 1, d + 1 + dother, 0
        c1 = v == 0
        q2 = p + t1
        v = vv[q2]
        if v == other:
            return 1, d + 1 + dother, 0
        c2 = v == 0
        q3 = p + t2
        v = vv[q3]
        if v == other:
            return 1, d + 1 + dother, 0
        c3 = v == 0
        cnt = c1 + c2 + c3
        if cnt == 0:
            return -1, 0, 0
        if cnt > 1:
            return 0, p, d
        if c1:
            cand = q
        elif c2:
            cand = q2
            dr = t1
            if dr == 1 or dr == -1:
                t1 = W
                t2 = -W
            else:
                t1 = 1
                t2 = -1
        else:
            cand = q3
            dr = t2
            if dr == 1 or dr == -1:
                t1 = W
                t2 = -W
            else:
                t1 = 1
                t2 = -1
        vv[cand] = mark
        p = cand
        d += 1


def flat_solve(rows, R, C, spos, epos):
    W = C + 2
    wall = b"#" * W
    g = wall + b"#" + b"##".join(rows) + b"#" + wall
    sr, sc = divmod(spos, C)
    er, ec = divmod(epos, C)
    s = (sr + 1) * W + sc + 1
    e = (er + 1) * W + ec + 1
    vv = bytearray(g.translate(VTAB))
    vv[s] = 1
    vv[e] = 2
    qa = [s]
    qb = [e]
    ha = 0
    hb = 0
    da = 0
    db = 0
    while ha < len(qa) and hb < len(qb):
        if len(qa) - ha <= len(qb) - hb:
            if len(qa) - ha == 1:
                code, x, y = walk(qa[ha], 1, 2, da, db, vv, W)
                if code == 1:
                    return x
                if code < 0:
                    return -1
                qa = [x]
                ha = 0
                da = y
            end = len(qa)
            app = qa.append
            while ha < end:
                p = qa[ha]
                ha += 1
                q = p - 1
                v = vv[q]
                if v == 0:
                    vv[q] = 1
                    app(q)
                elif v == 2:
                    return da + db + 1
                q = p + 1
                v = vv[q]
                if v == 0:
                    vv[q] = 1
                    app(q)
                elif v == 2:
                    return da + db + 1
                q = p - W
                v = vv[q]
                if v == 0:
                    vv[q] = 1
                    app(q)
                elif v == 2:
                    return da + db + 1
                q = p + W
                v = vv[q]
                if v == 0:
                    vv[q] = 1
                    app(q)
                elif v == 2:
                    return da + db + 1
            da += 1
        else:
            if len(qb) - hb == 1:
                code, x, y = walk(qb[hb], 2, 1, db, da, vv, W)
                if code == 1:
                    return x
                if code < 0:
                    return -1
                qb = [x]
                hb = 0
                db = y
            end = len(qb)
            app = qb.append
            while hb < end:
                p = qb[hb]
                hb += 1
                q = p - 1
                v = vv[q]
                if v == 0:
                    vv[q] = 2
                    app(q)
                elif v == 1:
                    return da + db + 1
                q = p + 1
                v = vv[q]
                if v == 0:
                    vv[q] = 2
                    app(q)
                elif v == 1:
                    return da + db + 1
                q = p - W
                v = vv[q]
                if v == 0:
                    vv[q] = 2
                    app(q)
                elif v == 1:
                    return da + db + 1
                q = p + W
                v = vv[q]
                if v == 0:
                    vv[q] = 2
                    app(q)
                elif v == 1:
                    return da + db + 1
            db += 1
    return -1


def bit_solve(openm, W, sbit, ebit, lpar):
    fa = 1 << sbit
    fb = 1 << ebit
    ava = openm ^ fa
    avb = openm ^ fb
    da = 0
    db = 0
    ca = 1
    cb = 1
    need = lpar
    while True:
        if ca <= cb:
            for _ in range(8):
                na = ((fa << 1) | (fa >> 1) | (fa << W) | (fa >> W)) & ava
                if not na:
                    return -1
                if need:
                    if na & fb:
                        return da + db + 1
                need ^= 1
                ava ^= na
                fa = na
                da += 1
            ca = fa.bit_count()
        else:
            for _ in range(8):
                nb = ((fb << 1) | (fb >> 1) | (fb << W) | (fb >> W)) & avb
                if not nb:
                    return -1
                if need:
                    if nb & fa:
                        return da + db + 1
                need ^= 1
                avb ^= nb
                fb = nb
                db += 1
            cb = fb.bit_count()


def main():
    try:
        name = os.listdir("/input")[0]
        f = open("/input/" + name, "rb")
        data = f.read()
        f.close()
        outname = "/output/" + (name[:-3] if name.endswith(".in") else name) + ".out"
    except Exception:
        data = os.read(0, 1048576)
        outname = None
    toks = data.split()
    if not toks:
        return
    T = int(toks[0])
    ans = []
    i = 1
    tab = TAB
    for _ in range(T):
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        rows = toks[i:i + R]
        i += R
        W = C + 1
        raw = b"0".join(rows) + b"0"
        L = len(raw)
        sbit = L - 1 - raw.find(b"S")
        ebit = L - 1 - raw.find(b"E")
        openm = int(raw.translate(tab), 2)
        openc = openm.bit_count()
        hv = openc
        if openc > 1500:
            hv = ((((openm << 1) | (openm >> 1)) & openm) & (((openm << W) | (openm >> W)) & openm)).bit_count()
        if hv * 5 < openc * 2:
            sr, sc = divmod(L - 1 - sbit, W)
            er, ec = divmod(L - 1 - ebit, W)
            ans.append(flat_solve(rows, R, C, sr * C + sc, er * C + ec))
        else:
            sr, sc = divmod(L - 1 - sbit, W)
            er, ec = divmod(L - 1 - ebit, W)
            lpar = (sr + sc + er + ec) & 1
            ans.append(bit_solve(openm, W, sbit, ebit, lpar))
    out = ("\n".join(map(str, ans)) + "\n").encode()
    if outname is None:
        os.write(1, out)
    else:
        fd = os.open(outname, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        os.write(fd, out)
    os._exit(0)


main()
