"""Exact-one scalar decisions on a random division, in integer bookkeeping units."""
from itertools import combinations,product
import numpy as np
from common import save


def patterns(ww,stride=1):
    # Read the floor of the total in cells of width stride.
    y=np.array(list(product(range(3),repeat=len(ww))),int)
    q=np.stack([(y==j)@ww for j in range(3)],axis=1)
    ids,code=np.unique(q//stride,return_inverse=True)
    code=code.reshape(q.shape)
    options=[]
    for target in range(len(ww)):
        seen={}
        for row,bit in zip(code[:,0],y[:,target]==0):
            if row in seen and seen[row]!=bit:
                break
            seen[row]=bit
        else:
            options.append((target,np.array([seen[i] for i in range(len(ids))])))
    return y,q,code,options


def brute(code):
    # Four sites. Enumerate arbitrary four local tables, checking every active triple.
    d=code.max()+1
    tables=np.array(list(product((0,1),repeat=d)),int)
    A,B,C,D=np.indices([len(tables)]*4).reshape(4,-1)
    idx=np.stack([A,B,C,D],axis=1)
    ok=np.ones(len(idx),bool)
    for triple in combinations(range(4),3):
        for z in code:
            ok&=np.sum(tables[idx[:,triple],z],axis=1)==1
    valid=tables[idx[ok]]
    for row in valid:
        assert np.all(row==row[0])
    return {tuple(row[0]) for row in valid}


def one(ww,stride=1,dust=0):
    y,q,code,ops=patterns(ww,stride)
    T=sum(ww)+dust
    if code.max()<=3:
        test=brute(code)
        assert test=={tuple(x[1]) for x in ops}
        methods=len(test)
    else:
        methods=""
    if not ops:
        return [dict(amounts="-".join(map(str,ww)),dust=dust,step=stride,
                     recoverable=0,brute=methods)]
    records=[]
    # A shared pure memory with orthogonal local labels and unequal amplitudes.
    probs=np.arange(1,len(ops)+1,dtype=float)
    probs/=probs.sum()
    branch=np.sqrt(probs)*np.exp(.21j*np.arange(len(ops)))
    for control in range(len(ops)+1):
        w=np.eye(len(ops))[control] if control<len(ops) else abs(branch)**2
        answers=np.array([tab[code] for k,tab in ops],int)
        assert np.all(answers.sum(axis=2)==1)
        rates=np.einsum("k,kij->ij",w,answers)
        marked=(rates*(q+dust/3)).sum(axis=1)/T
        expected=sum(ww[j]*w[a]/T for a,(j,_) in enumerate(ops))
        assert max(abs(rates.mean(axis=0)-1/3))<1e-9
        assert abs(marked.mean()-(1+2*expected)/3)<1e-9
        records.append(dict(amounts="-".join(map(str,ww)),dust=dust,step=stride,
                            recoverable=len(ops),brute=methods,
                            choice="memory" if control==len(ops) else ops[control][0]+1,
                            piece_fraction=expected,mean_lit=marked.mean(),port1=rates[:,0].mean()))
    return records


def main():
    rows=[]
    for w in ([],[1],[1,1],[1,2],[1,1,1],[1,2,3],[1,2,4],[2,2,5],[1,9],[1,99],[1,999]):
        for step in (1,2,5):
            rows.extend(one(w,step,3 if not w else 0))
    for rest in (2,9,99):
        rows.extend(one([1],1,rest))
    for depth in range(1,8):
        # Binary weights with the remaining tail replaced by its diffuse share.
        w=[2**j for j in range(depth-1,-1,-1)]
        assert sum(w)+1==2**depth
        rows.extend(one(w,1,1))
    keys=dict.fromkeys((k for row in rows for k in row),"")
    save("chosenpiece-data",[keys|t for t in rows])
    print(len(rows),[t for t in rows if t["amounts"]=="1-99" and t["step"]==1])


if __name__=="__main__":
    main()
