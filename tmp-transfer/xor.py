import re,base64
def ac(u):
    m=re.search(r'var d="([^"]+)";\s*var b=atob\(d\),n=b.length,u=new Uint8Array\(n\),s=(\d+),i;',u)
    b=bytearray(base64.b64decode(m.group(1))); s=int(m.group(2))
    for i in range(len(b)):
        s=(s*1103515245+12345)&0xffffffff; b[i]^=(s>>24)
    return b.decode('utf-8')
def kapa(u,t):
    m=re.search(r'var d="([^"]+)";\s*var b=atob\(d\),n=b.length,u=new Uint8Array\(n\),s=(\d+),i;',u)
    s=int(m.group(2)); b=bytearray(t.encode('utf-8'))
    h=2166136261
    for x in b: h=((h^x)*16777619)&0xffffffff
    for i in range(len(b)):
        s=(s*1103515245+12345)&0xffffffff; b[i]^=(s>>24)
    d=base64.b64encode(bytes(b)).decode()
    u=u[:m.start(1)]+d+u[m.end(1):]
    u=re.sub(r'if\(h!==\d+\)','if(h!==%d)'%h,u,1)
    return u
