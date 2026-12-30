"""44P. Parallel sampling by a shared Poisson process. Count every proposal."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from common import save


def encode(j):
    binary=f"{j:b}"
    k=f"{len(binary):b}"
    return "0"*(len(k)-1)+k+binary[1:]


def decode(bits):
    h=bits.index("1")
    k=int(bits[h:2*h+1],2)
    end=2*h+k
    return int("1"+bits[2*h+1:end],2),bits[end:]


def code_check():
    codes=[encode(j) for j in range(1,4097)]
    for j,c in enumerate(codes,1):
        assert len(c)==j.bit_length()+2*(j.bit_length().bit_length()-1)
        assert decode(c+"1011")== (j,"1011")
    cs=sorted(codes)
    assert not any(b.startswith(a) for a,b in zip(cs,cs[1:]))


def law(d,g):
    a=g*(math.pi if d==2 else 4)/2
    def avg(fn):
        if d==3:
            return quad(lambda z:fn(z)/2,-1,1,points=[0],epsabs=1e-12)[0]
        return quad(lambda t:fn(math.cos(t))/math.pi,0,math.pi,points=[math.pi/2],epsabs=1e-12)[0]
    b=0 if g==1 else brentq(lambda b:avg(lambda z:math.hypot(b,a*z))-1,0,1)
    def entropy(z):
        f=math.hypot(b,a*z)+a*z
        return f*math.log2(f) if f else 0.
    return a,b,math.hypot(b,a)+a,avg(entropy)


def stats(rng,d,n,g,size,mode):
    # Rotate each input to its own north pole. Only relative analyzer angles matter.
    a,b,cap,info=law(d,g)
    cap=cap**n
    angles=np.array([.42,2.1,1.28][:n])
    out=np.zeros((size,n),dtype=bool)
    best=np.full(size,np.inf)
    rank=np.zeros(size,dtype=int)
    work=np.zeros(size,dtype=int)
    time=np.zeros(size)
    todo=np.arange(size)
    j=0
    while len(todo):
        j+=1
        time[todo]+=rng.exponential(size=len(todo))
        if mode=="race":
            todo=todo[time[todo]<=cap*best[todo]]
        elif mode=="cut" and j>4:
            break
        if not len(todo):
            break
        work[todo]+=1
        v=rng.normal(size=(len(todo),n,d))
        v/=np.linalg.norm(v,axis=-1,keepdims=True)
        dot=a*v[:,:,0]
        f=(np.hypot(b,dot)+dot).prod(axis=1)
        if mode=="reject":
            chosen=rng.random(len(todo))*cap<f
        else:
            ratio=np.divide(time[todo],f,where=f>0,out=np.full(len(f),np.inf))
            # Force a first label on failure for the truncated control.
            chosen=(ratio<best[todo])|(rank[todo]==0)
            best[todo[chosen]]=ratio[chosen]
        vec=v[chosen]
        out[todo[chosen]]=vec[:,:,0]*np.cos(angles)+vec[:,:,1]*np.sin(angles)>0
        rank[todo[chosen]]=j
        if mode=="reject":
            todo=todo[~chosen]
    assert rank.min()>=1
    lengths=np.array([len(encode(i)) for i in range(1,rank.max()+1)])[rank-1]
    logrank=np.log2(rank)
    rec=dict(d=d,n=n,visibility=g,mode=mode,trials=size,lower=info,cap=cap,
             work=work.mean(),work_se=work.std(ddof=1)/math.sqrt(size),index=rank.mean(),
             logrank=logrank.mean(),bits=lengths.mean()/n,bits_se=lengths.std(ddof=1)/n/math.sqrt(size),
             upper=(n*info+2+2*math.log2(n*info+2))/n if mode=="race" else "")
    if mode!="cut":
        assert abs(rec["work"]-cap)<6*math.sqrt(cap*(cap-1)/size)+.001
    if mode=="race":
        assert rec["bits"]<rec["upper"]+6*rec["bits_se"]
    # Only here, after decoding, evaluate the prediction for the entire word.
    q=(1+g*np.cos(angles))/2
    stats=[]
    for word in range(2**n):
        yes=np.array(list(f"{word:0{n}b}"))=="1"
        pred=np.where(yes,q,1-q).prod()
        value=(out==yes).all(axis=1).mean()
        se=math.sqrt(pred*(1-pred)/size)
        passed=bool(abs(pred-value)<6*se+.001)
        if mode!="cut":
            assert passed
        stats.append(dict(d=d,n=n,visibility=g,mode=mode,trials=size,word="w"+f"{word:0{n}b}",
                          predicted=pred,measured=value,se=se,passed=passed))
    rec["tv"]=sum(abs(u["predicted"]-u["measured"]) for u in stats)/2
    return rec,stats


def main():
    code_check()
    rng=np.random.default_rng(4416)
    rows=[]
    joint=[]
    for d,n,g in [(2,1,1.),(3,1,1.),(3,2,1.),(3,3,1.),(3,2,.8),(3,2,0.)]:
        for size in [5000,50000]:
            for mode in ["race","reject","cut"]:
                row,h=stats(rng,d,n,g,size,mode)
                rows.append(row)
                joint.extend(h)
    save("sendbits-data",rows)
    save("sendbits-words",joint)
    rates=[]
    for d,g in [(2,1.),(3,1.),(3,.8)]:
        _,_,cap,info=law(d,g)
        for n in [1,2,3,4,8,16,32,64,128,256,512,1024,2048]:
            rates.append(dict(d=d,visibility=g,n=n,rate=info,upper=(n*info+2+2*math.log2(n*info+2))/n,
                              log2_work=n*math.log2(cap)))
    save("sendbits-rates",rates)


if __name__=="__main__":
    main()
