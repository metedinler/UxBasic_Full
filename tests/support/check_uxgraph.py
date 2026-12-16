"""Graph C ABI checks including directed reachability and CSV growth."""
import ctypes as c
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory
import re

H, I, D, S = c.c_void_p, c.c_int, c.c_double, c.c_char_p


def check_graph(call):
    seen = set()

    def fn(name, ret, sig, *args):
        symbol = "uxgraph_" + name
        value = call("uxgraph", symbol, ret, sig, *args)
        seen.add(symbol)
        return value

    def own(h, release="free"):
        if not h:
            raise ValueError("null graph or vector")
        stack.callback(fn, release, None, [H], h)
        return h

    def expect(h, name, wanted, *args, ret=I):
        got = fn(name, ret, [H]+[I]*len(args), h, *args)
        if got != wanted:
            raise ValueError(f"{name}{args}: {got} != {wanted}")

    with ExitStack() as stack, TemporaryDirectory() as tmp:
        g = own(fn("create", H, [I, I], 1, 1))
        expect(g, "add_vertex", 1)
        expect(g, "add_vertices", 2, 2)
        expect(g, "add_vertices", 0, 2**31-1)
        expect(g, "vcount", 4)
        expect(g, "is_directed", 1)
        for a, b in [(0, 1), (1, 2), (2, 2)]:
            expect(g, "add_edge", 1, a, b)
        expect(g, "add_edge", 0, 4, 0)
        expect(g, "ecount", 3)
        expect(g, "has_edge", 0, 1, 0)
        expect(g, "degree", 3, 2)
        expect(g, "in_degree", 2, 2)
        expect(g, "out_degree", 1, 2)
        expect(g, "self_loops", 1)
        expect(g, "components_count", 2)
        expect(g, "is_connected", 0)
        for a, b, distance in [(0, 2, 2), (2, 0, -1), (0, -1, -1), (0, 4, -1), (2, 2, 0)]:
            expect(g, "shortest_distance", distance, a, b)
            expect(g, "path_exists", int(distance >= 0), a, b)
        for name, mode, expected in [
            ("degree_vector", 0, [1, 2, 3, 0]), ("degree_vector", 1, [0, 1, 2, 0]),
            ("degree_vector", 2, [1, 1, 1, 0]), ("bfs_distances", 0, [0, 1, 2, -1]),
        ]:
            v = own(fn(name, H, [H, I], g, mode), "vec_free")
            expect(v, "vec_count", len(expected))
            for i, value in enumerate(expected):
                expect(v, "vec_get", value, i, ret=D)

        full = own(fn("make_complete", H, [I, I], 4, 0))
        expect(full, "triangle_count", 4)
        expect(full, "transitivity", 1, ret=D)
        expect(full, "density", 1, ret=D)
        cycle = own(fn("make_cycle", H, [I, I], 4, 1))
        expect(cycle, "shortest_distance", 3, 0, 3)
        path = own(fn("make_path", H, [I, I], 301, 0))
        expect(path, "shortest_distance", 300, 300, 0)
        csv = Path(tmp) / "edges.csv"
        if fn("write_edgelist_csv", I, [H, S], path, bytes(csv)) != 1:
            raise ValueError("write")
        loaded = own(fn("read_edgelist_csv", H, [S, I], bytes(csv), 0))
        expect(loaded, "ecount", 300)
        expect(loaded, "shortest_distance", 300, 0, 300)
        for row in ("-1,1", "0,2147483647"):
            csv.write_text("from,to\n0,1\n"+row+"\n")
            if fn("read_edgelist_csv", H, [S, I], bytes(csv), 1):
                raise ValueError(row)
        if Path("/dev/full").is_char_device():
            if fn("write_edgelist_csv", I, [H, S], full, b"/dev/full"):
                raise ValueError("write failure ignored")
    header = Path(__file__).resolve().parents[2] / "runtime_ext/uxgraph/uxgraph.h"
    names = set(re.findall(r"\buxgraph_\w+(?=\s*\()", header.read_text()))
    if seen != names:
        raise ValueError(names ^ seen)
    print("PASS uxgraph", len(seen))
