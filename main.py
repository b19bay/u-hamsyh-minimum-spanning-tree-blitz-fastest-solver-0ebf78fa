import os
from _json import make_scanner


class _Ctx:
    parse_float = float
    parse_int = int
    parse_constant = float
    object_hook = None
    object_pairs_hook = None
    memo = {}
    strict = True


_scan = make_scanner(_Ctx())


def main():
    inp = os.getenv('MAKEFUN_INPUT_DIR', '/input')
    out = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(inp)[0]
    fd = os.open(inp + '/' + name, os.O_RDONLY)
    data = os.read(fd, 4194304)
    a = _scan('[' + data.replace(b' ', b',').replace(b'\n', b',').decode()
              + '0]', 0)[0]
    n = a[0]
    if n == 1:
        ans = 0
    else:
        edges = [w << 32 | u << 16 | v
                 for u, v, w in zip(a[2::3], a[3::3], a[4::3])]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            u = e >> 16 & 65535
            v = e & 65535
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
                total += e >> 32
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    fd = os.open(out + '/' + name[:-2] + 'out',
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, b'%d\n' % ans)
    os._exit(0)


main()
