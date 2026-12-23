import os


def expand_level(frontier, dist_self, dist_other, depth_self, word_set, length, best, lower):
    nd = depth_self + 1
    new_frontier = []
    append = new_frontier.append
    get_other = dist_other.get
    for w in frontier:
        buf = bytearray(w)
        for i in range(length):
            orig = buf[i]
            for c in range(97, 123):
                if c == orig:
                    continue
                buf[i] = c
                cand = bytes(buf)
                if cand in word_set and cand not in dist_self:
                    dist_self[cand] = nd
                    append(cand)
                    od = get_other(cand)
                    if od is not None:
                        total = nd + od
                        if best is None or total < best:
                            best = total
                            if best == lower:
                                return new_frontier, best
            buf[i] = orig
    return new_frontier, best


def solve_case(word_set, start, target, length):
    if start == target:
        return 0
    dist_f = {start: 0}
    dist_b = {target: 0}
    front_f = [start]
    front_b = [target]
    df = 0
    db = 0
    best = None
    lower = sum(1 for a, b in zip(start, target) if a != b)
    while front_f and front_b:
        if best is not None and df + db >= best:
            break
        if len(front_f) <= len(front_b):
            front_f, best = expand_level(front_f, dist_f, dist_b, df, word_set, length, best, lower)
            df += 1
        else:
            front_b, best = expand_level(front_b, dist_b, dist_f, db, word_set, length, best, lower)
            db += 1
    return best if best is not None else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        raise FileNotFoundError(in_dir)
    with open(os.path.join(in_dir, in_name), "rb") as f:
        toks = f.read().split()
    it = iter(toks)
    t = int(next(it))
    answers = []
    for _ in range(t):
        length = int(next(it))
        n = int(next(it))
        start = next(it)
        target = next(it)
        words = [next(it) for _ in range(n)]
        answers.append(str(solve_case(set(words), start, target, length)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w", encoding="ascii", newline="\n") as f:
        f.write("\n".join(answers))
        if answers:
            f.write("\n")


if __name__ == "__main__":
    main()
