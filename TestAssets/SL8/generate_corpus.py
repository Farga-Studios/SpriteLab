#!/usr/bin/env python3
"""Generate and validate the SL8 synthetic corpus using only Python stdlib."""
import argparse, hashlib, json, struct, zlib
from pathlib import Path

def grid(w,h,cw,ch,x=0,y=0,sx=0,sy=0,right=0,bottom=0):
    return [[a,b,cw,ch] for b in range(y,h-bottom-ch+1,ch+sy)
            for a in range(x,w-right-cw+1,cw+sx)]

def chunk(t,b):
    return struct.pack(">I",len(b))+t+b+struct.pack(">I",zlib.crc32(t+b)&0xffffffff)

def png(w,h,pixels):
    raw=b"".join(b"\0"+pixels[y*w*4:(y+1)*w*4] for y in range(h))
    return b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,6,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")

def rect(p,w,x,y,rw,rh,color):
    for yy in range(y,y+rh):
        start=(yy*w+x)*4
        p[start:start+rw*4]=bytes(color)*rw

def make(out):
    out.mkdir(parents=True,exist_ok=True)
    cases=[]
    def add(id,w,h,regions,*,empty=(),opaque=False,mode="grid",special=None,expected=None):
        p=bytearray(bytes((18,24,33,255) if opaque else (0,0,0,0))*(w*h))
        for i,(x,y,rw,rh) in enumerate(regions):
            assert rw>0 and rh>0 and x>=0 and y>=0 and x+rw<=w and y+rh<=h
            if i in empty: continue
            c=(60+i*37%190,70+i*59%180,80+i*83%170,255)
            pad=min(3,(min(rw,rh)-1)//2)
            rect(p,w,x+pad,y+pad,rw-2*pad,rh-2*pad,c)
            rect(p,w,x+pad,y+pad,1,1,(255,255,255,255))
        if special=="separate":
            p=bytearray(w*h*4)
            rect(p,w,8,8,14,24,(220,90,70,255)); rect(p,w,26,12,5,16,(240,220,80,255))
        if special=="touch":
            p=bytearray(w*h*4)
            rect(p,w,4,8,20,20,(220,90,70,255)); rect(p,w,24,8,20,20,(70,190,220,255))
        data=png(w,h,p)
        name=id+".png"
        (out/name).write_bytes(data)
        cases.append(dict(id=id,file=name,width=w,height=h,regions=regions,mode=mode,
            empty_indices=list(empty),opaque=opaque,sha256=hashlib.sha256(data).hexdigest(),
            rgba_sha256=hashlib.sha256(p).hexdigest(),expected=expected or {}))
    add("U01",128,96,grid(128,96,32,32))
    add("U02",240,96,grid(240,96,48,48))
    add("U03",256,128,grid(256,128,64,64))
    add("U04",192,256,grid(192,256,32,64))
    add("U05",288,96,grid(288,96,96,48))
    add("U06",70,70,grid(70,70,32,32,3,3,right=3,bottom=3))
    add("U07",103,73,grid(103,73,32,32,3,3,2,2),expected={"gap_point":[35,3],"gap_hit":None})
    add("U08",100,70,grid(100,70,32,32,4,6))
    add("U09",97,64,grid(97,64,48,32),expected={"remainder_x":1})
    add("U10",96,64,grid(96,64,32,32),empty=(1,4))
    add("U11",96,64,grid(96,64,32,32),empty=(4,5))
    irregular=[[2,3,20,30],[40,7,30,18],[75,50,45,40]]
    add("U12",128,96,irregular,mode="manual")
    add("U13",128,96,irregular,mode="manual",expected={"pivots":[[10,28],[15,16],[22,38]]})
    add("U14",2048,2048,grid(2048,2048,512,512))
    add("U15",40,40,[[8,8,23,24]],mode="manual",special="separate",expected={"detector_grouping_not_guaranteed":True})
    add("U16",48,40,[[4,8,20,20],[24,8,20,20]],mode="manual",special="touch",expected={"detector_split_not_guaranteed":True})
    add("U17",96,64,grid(96,64,32,32),opaque=True,mode="manual")
    add("U18",128,96,irregular,mode="atlas")
    add("U19",64,64,[[4,4,12,24]],mode="atlas",expected={"rotated":True,"original_size":[24,12]})
    add("U20",37,59,[[0,0,37,59]],mode="single")
    add("U21",128,96,irregular,mode="manual",expected={"sequence":[0,1,0,2],"durations_ms":[100,125,150,200]})
    (out/"manifest.json").write_text(json.dumps({"schema":1,"cases":cases,"pending":["U22: authorized real SEALSWORN fixture"]},indent=2)+"\n",encoding="utf-8")
    return cases

def validate(out):
    m=json.loads((out/"manifest.json").read_text(encoding="utf-8"))
    counts=[12,10,8,24,6,4,6,6,4,6,6,3,3,16,1,2,6,3,1,1,3]
    assert len(m["cases"])==len(counts)
    for i,c in enumerate(m["cases"]):
        assert c["id"]==f"U{i+1:02}" and len(c["regions"])==counts[i]
        b=(out/c["file"]).read_bytes()
        assert hashlib.sha256(b).hexdigest()==c["sha256"]
        assert b[:8]==b"\x89PNG\r\n\x1a\n"
        pos=8; compressed=b""; dimensions=None
        while pos<len(b):
            n=struct.unpack_from(">I",b,pos)[0]; t=b[pos+4:pos+8]; d=b[pos+8:pos+8+n]
            assert zlib.crc32(t+d)&0xffffffff==struct.unpack_from(">I",b,pos+8+n)[0]
            if t==b"IHDR": dimensions=struct.unpack(">IIBBBBB",d)
            if t==b"IDAT": compressed+=d
            pos+=12+n
        w,h=c["width"],c["height"]
        assert dimensions==(w,h,8,6,0,0,0)
        raw=zlib.decompress(compressed); stride=w*4+1
        assert len(raw)==h*stride and all(raw[y*stride]==0 for y in range(h))
        p=b"".join(raw[y*stride+1:(y+1)*stride] for y in range(h))
        assert hashlib.sha256(p).hexdigest()==c["rgba_sha256"]
        for j,(x,y,rw,rh) in enumerate(c["regions"]):
            assert 0<=x<x+rw<=w and 0<=y<y+rh<=h
            if not c["opaque"]:
                visible=any(any(p[(yy*w+x)*4+3:(yy*w+x+rw)*4:4]) for yy in range(y,y+rh))
                assert visible==(j not in c["empty_indices"])
    print(f"Validated {len(counts)} synthetic PNG fixtures; U22 pending.")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("output",type=Path)
    ap.add_argument("--validate-only",action="store_true")
    args=ap.parse_args()
    if not args.validate_only: make(args.output)
    validate(args.output)
