import os

name = os.listdir('/input')[0]
nums = list(map(int, open('/input/' + name, 'rb').read().split()))
n, m = nums[0], nums[1]
edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))

parent = list(range(n))
size = [1] * n


def find(x):
    root = x
    while parent[root] != root:
        root = parent[root]
    while parent[x] != root:
        parent[x], x = root, parent[x]
    return root


total = 0
taken = 0
for w, u, v in edges:
    ru, rv = find(u), find(v)
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            break

os.makedirs('/output', exist_ok=True)
with open('/output/' + name[:-3] + '.out', 'w') as fh:
    fh.write(str(total if taken == n - 1 else -1) + '\n')
