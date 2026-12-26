import struct
d = open('scene.pkg','rb').read()
p = 0
def num():
    global p
    v = struct.unpack_from('<I', d, p)[0]; p += 4
    return v
def text():
    global p
    n = num(); v = d[p:p+n].decode('utf8'); p += n
    return v

text()  # version header
files = [(text(), num(), num()) for _ in range(num())]
for name, off, size in files:
    data = d[p+off:p+off+size]
    out = name.split('/')[-1]
    a = data.find(b'\x89PNG'); e = data.find(b'IEND', a)
    if name.endswith('.tex') and a >= 0 and e >= 0:
        open(out + '.png','wb').write(data[a:e+8])
    elif name == 'scene.json' or name.endswith(('.otf','.ttf')):
        open(out,'wb').write(data)