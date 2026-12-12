import os

# Minimum spanning tree total weight (Kruskal + union-find), exact integers.
# Reads the single graph from MAKEFUN_INPUT_DIR (or /input) and writes the
# answer to MAKEFUN_OUTPUT_DIR (or /output). Standard input/output unused.
# Input: first line n m; then m lines u v w (0-based, undirected, loops and
# repeated edges allowed, 0 <= w < 2**62). Output: one line, the MST total
# weight, or -1 when the graph is not connected (a single vertex is 0).

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(in_dir)
    name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    # Parse: one flat int list, then slice it into the three columns and zip
    # them into (weight, u, v) triples. Slicing and zip run in C and beat a
    # per-edge comprehension by ~25% on a 100k-edge input.
    nums = list(map(int, data.split()))
    n = nums[0]
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    ans = total if taken == need else -1
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
