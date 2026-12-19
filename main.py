import os


def solve_one(length, start, target, words):
    if start == target:
        return 0
    buckets = {}
    for word in words:
        for i in range(length):
            key = word[:i] + b"*" + word[i + 1:]
            if key in buckets:
                buckets[key].append(word)
            else:
                buckets[key] = [word]
    dist = {start: 0}
    frontier = [start]
    while frontier:
        nxt = []
        for word in frontier:
            d = dist[word] + 1
            for i in range(length):
                key = word[:i] + b"*" + word[i + 1:]
                bucket = buckets[key]
                if bucket:
                    buckets[key] = []  # every word in it is now reached
                    for nb in bucket:
                        if nb not in dist:
                            if nb == target:
                                return d
                            dist[nb] = d
                            nxt.append(nb)
        frontier = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(n for n in sorted(os.listdir(in_dir)) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        lines = f.read().split(b"\n")
    idx = 1
    out = []
    for _ in range(int(lines[0])):
        length, n = map(int, lines[idx].split())
        start, target = lines[idx + 1].split()
        words = lines[idx + 2:idx + 2 + n]
        idx += 2 + n
        out.append(str(solve_one(length, start, target, words)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
