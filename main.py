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
_T = bytes.maketrans(b' \n', b',,')


def main():
    inp = os.getenv('MAKEFUN_INPUT_DIR', '/input')
    out = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(inp)[0]
    fd = os.open(inp + '/' + name, os.O_RDONLY)
    data = os.read(fd, 4194304)
    a = _scan('[' + data.translate(_T).decode() + '0]', 0)[0]
    n = a[0]
    if n == 1:
        ans = 0
    else:
        us = a[2::3]
        vs = a[3::3]
        ws = a[4::3]
        edges = list(range(a[1]))
        edges.sort(key=ws.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in edges:
            u = us[i]
            v = vs[i]
            ru = parent[u]
            rv = parent[v]
            if ru == rv:
                continue
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    fd = os.open(out + '/' + name[:-2] + 'out',
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, b'%d\n' % ans)
    os._exit(0)


main()
