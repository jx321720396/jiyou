import struct, zlib

def pack(fmt,*v):
    return struct.pack('<'+fmt,*v)
def chunk(t,body):
    return pack('IH',6+len(body),t)+body
def ase(file,layers):
    w,h=layers[0][1].size
    data=b''
    for i,(name,img,visible) in enumerate(layers):
        s=name.encode()
        data+=chunk(0x2004,pack('6HB3xH',int(visible),0,0,0,0,0,255,len(s))+s)
        data+=chunk(0x2005,pack('HhhBHh5xHH',i,0,0,255,2,0,w,h)+zlib.compress(img.tobytes()))
    frame=pack('IHHH2xI',16+len(data),0xf1fa,len(layers)*2,100,len(layers)*2)+data
    file.write_bytes(pack('I5HIH8xB3xHBBhhHH84x',128+len(frame),0xa5e0,1,w,h,32,1,100,0,0,1,1,0,0,128,128)+frame)

