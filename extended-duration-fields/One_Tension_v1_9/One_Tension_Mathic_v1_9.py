"""TRYX Yang Mills N | Mathic v1.9 | standard Python 3.9+ and C++17 for the Q1.a replay.
Use --verify for the full score and Lean audit. Use --lyrics for the annotated score. Run without arguments for a JSON receipt. Use --spectral for the exact core, --continuum for SC106-108.
Full verification requires Lean and Mathlib on the project search path. The default mode
compiles the included local Q1.a control in a temporary directory. Review before use.
"""
import argparse, json, math, subprocess, sys, tempfile
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations_with_replacement, product

def require(condition, why):
    if not condition:
        raise ValueError(why)

def constants(g, a):
    require(isinstance(g,F) and isinstance(a,F) and min(g,a)>0, 'positive rational g and a required')
    return g*g/(2*a), 2/(a*g*g) # d and t, where diagonal = d*n*(n+2)+2t

def modes(v):
    return sum(x*x for x in v)

def form(v,d,t):
    # Independent evaluation in link-energy units with zero extension at both ends.
    u=[0]+list(v)+[0]
    return d*sum(n*(n+2)*x*x for n,x in enumerate(v))+t*sum((x-y)**2 for x,y in zip(u,u[1:]))

def jacobi(v,d,t):
    return sum((d*n*(n+2)+2*t)*x*x for n,x in enumerate(v))-2*t*sum(x*y for x,y in zip(v,v[1:]))

def exact_controls():
    # Four signed coordinates. The general identity is proved in the companion text.
    checked=lost=0
    for g in (F(1,5),F(1),F(7,3)):
        d,t=constants(g,F(1))
        for v in product(range(-2,3),repeat=4):
            if not any(v):continue
            q=form(v,d,t)
            require(q==jacobi(v,d,t),'independent form mismatch')
            for k in (1,2,5,17):
                shifted=[0]*k+list(v)
                delta=form(shifted,d,t)-q
                debit=d*k*(k+2)*modes(v)
                residual=2*d*k*sum(n*x*x for n,x in enumerate(v))
                require(delta==debit+residual and residual>=0,'shift accounting')
                checked+=1
                if delta!=debit:lost+=1
    require(0<lost<checked,'residual control inactive')
    # Break a seam and change one interaction coefficient.
    d,t=constants(F(1),F(1))
    seam=form([1],d,t)+form([0,1],d,t)-form([1,1],d,t)
    require(seam==2*t and seam>0,'seam deletion escaped')
    changed=jacobi([1,1],d,t)!=jacobi([1,1],d,2*t)
    require(changed,'coupling mutation escaped')
    return dict(signed_shifts=checked,omitted_nonzero_remainders_detected=lost,
                seam_deletion_detected=seam==2*t and seam>0,coupling_change_detected=changed)

def counts(d,t,m,x):
    """Bounds on number of full eigenvalues strictly below x by inertia.
    Integer continuants are positively scaled leading principal determinants.
    A zero internal minor is skipped. A zero final minor is flagged.
    """
    tail=d*m*(m+2)-x
    require(tail>0,'tail too short for threshold')
    L=math.lcm(d.denominator,t.denominator,x.denominator)
    D,T,X=(int(y*L) for y in (d,t,x))
    u,v=0,1
    last=1
    flips=0
    for n in range(m-1):
        u,v=v,(D*n*(n+2)+2*T-X)*v-T*T*u
        if v:
            sign=1 if v>0 else -1
            flips+=sign!=last
            last=sign
    direct=(D*(m-1)*(m+1)+2*T-X)*v-T*T*u
    w=D*m*(m+2)-X
    corrected=direct*w-T*T*v
    def inertia(z):return flips+int(z*last<0)
    return inertia(direct),inertia(corrected),bool(direct and corrected)

def bracket(d,t,m,i,retries=5):
    # Search only the finite principal block. Certify endpoints separately
    # on the full infinite operator, with a rigorous tail correction.
    scale=10**11
    lo=0
    hi=scale
    while True:
        while d*m*(m+2)<=F(hi,scale):m*=2
        if counts(d,t,m,F(hi,scale))[0]>i:break
        hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if counts(d,t,m,F(mid,scale))[0]<=i:lo=mid
        else:hi=mid
    l,r=F(lo-1,scale),F(hi+1,scale)
    lower,upper,nz=counts(d,t,m,l)
    if upper>i or not nz:
        require(retries>0,'uncertain lower endpoint')
        return bracket(d,t,2*m,i,retries-1)
    lower,upper,nz=counts(d,t,m,r)
    require(lower>i and nz,'uncertain upper spectral endpoint')
    return l,r,m

def dec(x):
    z=x*10**11
    require(z.denominator==1 and z>=0,'decimal grid')
    return '%d.%011d'%divmod(z.numerator,10**11)

def certify_gap(p,q,r,s,floor):
    require(p<=q<r<=s and floor>0 and r-q>=floor,'gap bracket')
    return r-q,s-p

def repair_checks():
    rejected=[]
    for label,edges in [('upper endpoint only',(0,1,2,3)),('touching',(0,1,1,4)),
                        ('reversed ground',(1,0,3,4)),('reversed first',(0,1,4,3))]:
        try: certify_gap(*edges,F(3,2))
        except ValueError: rejected.append(label)
        else: raise ValueError('invalid enclosure accepted '+label)
    require(certify_gap(0,1,F(5,2),4,F(3,2))==(F(3,2),4),'equality rejected')
    # Exercise both production paths with deliberately faulty inputs.
    from unittest.mock import patch
    def fake_bracket(d,t,m,i):
        return (F(2),F(3),m) if i else (F(0),F(1),m)
    real_form=form
    def split_form(v,d,t):
        if v==[1,1]:
            return real_form([1],d,t)+real_form([0,1],d,t)
        return real_form(v,d,t)
    fired=[]
    for symbol,fault,call,reason in [
        ('form',split_form,exact_controls,'seam deletion escaped'),
        ('bracket',fake_bracket,lambda: spectral(F(1)),'gap bracket')]:
        with patch.dict(globals(),{symbol:fault}):
            try: call()
            except ValueError as exc:
                if str(exc)!=reason: raise
                fired.append(symbol)
            else: raise ValueError('control bypassed '+symbol)
    return dict(injected_faults_rejected=fired,rejected_intervals=rejected,exact_floor_equality='PASS',gap_endpoint='r-q')

def spectral(g,a=F(1)):
    d,t=constants(g,a)
    m=max(12,math.ceil(18/g))
    p,q,bound=bracket(d,t,m,0)
    r,s,bound2=bracket(d,t,m,1)
    lower,upper=certify_gap(p,q,r,s,3*d)
    return dict(g=str(g),a=str(a),retained_modes=[bound,bound2],
                ground=[dec(p),dec(q)],first=[dec(r),dec(s)],
                gap=[dec(lower),dec(upper)],one_tension_floor=str(3*d))

def spectral_report():
    return dict(scope='one open SU(2) plaquette, all character levels',
                controls=exact_controls(),
                enclosures=[spectral(g) for g in (F(2,5),F(1,5),F(1,10),F(1,20),F(1))])


def coverage():
    """Exact center tests and commuting fifth-root cases from the December 18 audit."""
    def check(ok):require(ok,"coverage control")
    # Central character test with the conventional center types as INPUTS.
    cases = pairs = rejected = 0
    for family,ranks in [('A',range(1,17)),('B',range(2,17)),('C',range(3,17)),
                         ('D',range(4,17)),('G',[2]),('F',[4]),('E',[6,7,8])]:
        for n in ranks:
            m=dict(A=n+1,B=2,C=2,D=4,G=1,F=1,E=9-n)[family]
            klein=family=='D' and n%2==0
            Z=range(m)
            subgroups=([[0],[0,1],[0,2],[0,3],list(Z)] if klein else
                       [list(range(0,m,s)) for s in range(1,m+1) if m%s==0])
            def character(a,x):
                return ((a&x&1)+((a&x)>>1))%2 if klein else (a*x)%m
            for K in subgroups:
                cases+=1
                allowed=[a for a in Z if all(character(a,k)==0 for k in K)]
                rejected+=m-len(allowed)
                sig=[tuple(character(a,x) for a in allowed) for x in Z]
                for x,y in product(Z,repeat=2):
                    pairs+=1
                    check((sig[x]==sig[y])==((x^y if klein else (x-y)%m) in K))
    check((cases,pairs,rejected)==(169,7360,407))
    
    
    # Joint diagonal fifth roots, determinant one in each coordinate.
    dirs=((1,0),(0,1),(1,1),(1,-1),(-2,1),(-3,1))
    def shift(s,i,j):
        return tuple(sorted(5*((k//5+i)%5)+(k+j)%5 for k in s))
    def read(s):
        return tuple(tuple(sorted((a*(k//5)+b*(k%5))%5 for k in s)) for a,b in dirs)
    seen=[set() for _ in range(4)]
    quotient={}
    num=0
    for s in combinations_with_replacement(range(25),5):
        if sum(k//5 for k in s)%5 or sum(k%5 for k in s)%5:
            continue
        num+=1
        key=read(s)
        for i in range(4):
            seen[i].add(key[:3+i])
        truth=min(shift(s,i,j) for i,j in product(range(5),repeat=2))
        # Requires joint eigenpair addresses. Separate marginal spectra do not supply these.
        anchored=min(read(shift(s,-(k//5),-(k%5))) for k in s)
        check(quotient.setdefault(anchored,truth)==truth)
    counts=list(map(len,seen))
    check(num==4755 and counts==[4151,4746,4751,4755])
    check(len(quotient)==len(set(quotient.values()))==195)
    
    return dict(center_cases=cases,pairs=pairs,rejected=rejected,directional_counts=counts,anchored_classes=len(quotient))

def zipper():
    # Oriented, based edges. Compare the boundary word independently at every size.
    def inv(w):return [-u for u in reversed(w)]
    def mul(*words):
        stack=[]
        for w in words:
            for u in w:
                if stack and stack[-1]==-u:stack.pop()
                else:stack.append(u)
        return stack
    def T(h,w):return mul(h,w,inv(h))
    checks=0
    def fold(x,y,n):
        nonlocal checks
        def X(x,y,n):return [1+2*(x+i+257*y) for i in range(n)]
        def Y(x,y,n):return [2+2*(x+257*(y+i)) for i in range(n)]
        B=mul(X(x,y,n),Y(x+n,y,n),inv(X(x,y+n,n)),inv(Y(x,y,n)))
        if n==1:return B
        h=n//2
        p=fold(x,y,h)
        q=T(X(x,y,h),fold(x+h,y,h))
        r=T(Y(x,y,h),fold(x,y+h,h))
        s=T(Y(x,y,h)+X(x,y+h,h),fold(x+h,y+h,h))
        require(mul(q,p,s,r)==B and mul(inv(p),inv(q),B,inv(r))==s,'fourth recovery')
        require(mul(inv(q),inv(p),B,inv(r))!=s,'swapped words escaped')
        checks+=1
        return B
    boundary=fold(0,0,128)
    require(len(boundary)==512 and checks==5461,'incomplete tree')
    return checks

def replay_preparation():
    # The embedded owned sources are written only to a fresh temporary directory.
    with tempfile.TemporaryDirectory() as folder:
        for name,body in PREPARATION.items():
            (Path(folder)/name).write_text(body, encoding='utf-8')
        raw=subprocess.check_output([sys.executable,'-B','check_q1_coupling.py','native.json'],
                                    cwd=folder,text=True)
        r=json.loads(raw)
        require(r['valid']['verdict']=='PASS' and len(r['rejected'])==5,'preparation')
        return r

def spacetime_report():
    """SC106-108. Units c=hbar=1. A sample sector with primes 2 and 3.
    Integer and Fraction checks are exact. exp/log checks are diagnostics.
    The continuum and all-sector arguments are in the text.
    """
    # In the equivalent flat measure chart, test a unit tensor tent wavepacket.
    # Use symmetric nodes; weights for nonzero positive indices include reflections.
    rows=[]
    for j in range(7):
        n=2**j
        one=sum((1 if k==0 else 2)*(n-k)**2 for k in range(n))
        require(F(one,n**3)==F(2,3)+F(1,3*n*n),'tent quadrature')
        w=[(1 if k==0 else 2)*(n-k)**2 for k in range(n)]
        def terms():
            for x,y,z in product(range(n),repeat=3):
                e=math.sqrt(1+(x*x+y*y+z*z)/(n*n))
                yield w[x]*w[y]*w[z],2**(-e)
        c1=math.fsum(r*s for r,s in terms())/one**3
        c2=math.fsum(r*s*s for r,s in terms())/one**3
        require(3/16-1e-13<=c1-c2<=1/4+1e-13,'positive two-time margin')
        require(c1<=.5+1e-13 and c2<=c1/2+1e-13,'retention')
        rows.append(dict(mesh='1/'+str(n),nodes=(2*n-1)**3,
                         norm2_before_normalizing=str(F(one,n**3)**3),
                         C1=c1,C2=c2,D=c1-c2))
    # Projective consistency of flat-measure dyadic cube weights.
    # In one dimension the interval [k/n,(k+1)/n] lies inside [0,1].
    def weight(k,n):
        return F((n-k)**3-(n-k-1)**3,3*n**3)
    folds=0
    for j in range(10):
        n=2**j
        for k in range(n):
            require(weight(k,n)==weight(2*k,2*n)+weight(2*k+1,2*n),'lost shell mass')
            folds+=1
    # Creation/annihilation algebra in unnormalized polynomial coordinates:
    # a=d/dx, a*=x. No artificial upper Fock boundary.
    def act(p,i,create):
        v=list(p)
        coef=1 if create else v[i]
        v[i]+=1 if create else -1
        return tuple(v),coef
    def pair(p,i,j,reverse):
        a,b=(i,False),(j,True)
        if reverse:a,b=b,a
        q,c=act(p,*b)
        if not c:return None,0
        q,d=act(q,*a)
        return q,c*d
    cases=0
    for p in product(range(8),repeat=3):
        # First two labels share a prime and retain distinct coordinates.
        for i,j in product(range(3),repeat=2):
            u,c=pair(p,i,j,False)
            v,d=pair(p,i,j,True)
            require(c-d==int(i==j) and (not d or u==v) and
                    (i!=j or u==p),'CCR or noncollision error')
            cases+=1
    # Demonstrate the effect of erasing a two-particle intermediate.
    p=(1,0,0)
    require(pair(p,0,0,False)[1]==2 and pair(p,0,0,True)[1]==1,
            'two-particle control')
    # Mass shell and Lorentz boost by rational rapidity parameters, (+---).
    def mink(u):return u[0]**2-sum(v*v for v in u[1:])
    boosts=0
    for x,y,z in product(range(-3,4),repeat=3):
        a,b,c=F(x,7),F(y,7),F(z,7)
        r=a*a+b*b+c*c
        u=[(1+r)/(1-r),2*a/(1-r),2*b/(1-r),2*c/(1-r)]
        v=[(5*u[0]+3*u[1])/4,(3*u[0]+5*u[1])/4,u[2],u[3]]
        require(mink(u)==mink(v)==1 and v[0]>=1,'boost')
        boosts+=1
    return dict(scope='SC106-108 comparison field on R^1,3, free scalar Fock',
                analytic_gap='log(p_min)',example_label_prime=2,
                packet_difference_lower_bound='3/16',dyadic_folds=folds,
                exact_CCR_cases=cases,shell_boosts=boosts,
                dropped_two_particle_path_commutator=-1,full_commutator=1,
                quadrature=rows)

def short_distance_report():
    """Replay the archived compact and weak-limit programs with assertions enabled."""
    from itertools import combinations
    import re
    with tempfile.TemporaryDirectory() as folder:
        for name,body in PRISM.items():
            (Path(folder)/name).write_text(body,encoding='utf-8')
        def run(s):
            return subprocess.check_output([sys.executable,'-E','-s','-B',s],cwd=folder,text=True)
        compact=json.loads(run('check_m3_compact_two_distance.py'))
        trace=run('check_m3_full_trace_prism.py').splitlines()
    trace=[re.findall(r'[0-9]+[.][0-9]+',line) for line in trace]
    require(len(trace)==3 and all(len(x)==2 and 0<F(x[0])<F(x[1]) for x in trace),'trace enclosures')
    require(F(compact['weak_coupling_limit_ratio'][0])>F(trace[2][1]),'channel substitution undetected')
    # Verify finite Ward coefficients independently for each incident link-face pair.
    vertices=list(product(range(2),range(2),range(5)))
    def step(x,i):return tuple(v+int(i==j) for j,v in enumerate(x))
    faces=[]
    for x in vertices:
        for i,j in combinations(range(3),2):
            y,z=step(x,i),step(x,j)
            w=step(y,j)
            if w in vertices:faces.append((x,y,w,z))
    pairs=0
    for face in faces:
        for i in range(4):
            link=face[i],face[(i+1)%4]
            share=[F(int(x in face),4)-F(int(x in link),2) for x in vertices]
            require(sum(share)==0 and sum(abs(x) for x in share)==1,'Ward shares')
            require(sum(share)-F(1,4)!=0,'omitted share undetected')
            pairs+=1
    require(pairs==84,'prism incidence count')
    # Count labelled Wick pairings without self contractions.
    def wick(ns):
        if not any(ns):return 1
        i=next(k for k,x in enumerate(ns) if x)
        terms=0
        for j in range(i+1,len(ns)):
            if ns[j]:
                rem=list(ns);rem[i]-=1;rem[j]-=1
                terms+=ns[j]*wick(rem)
        return terms
    mult=[wick(s) for s in [(2,2),(2,2,2),(4,4),(4,4,4)]]
    require(mult==[2,8,24,1728],'Wick powers')
    # Exact Taylor coefficients of two smooth external factors f(+r/2) f(-r/2).
    # f is a polynomial here. These checks do not prove a continuum OPE.
    tests=0
    for a,b,c,d in product(range(-2,3),repeat=4):
        p=[F(a),F(b,2),F(c,8),F(d,48)]
        coef=[sum(p[i]*p[j]*(-1)**j for i in range(4) for j in range(4) if i+j==k)
              for k in range(4)]
        require(coef==[a*a,0,F(a*c-b*b,4),0],'bilocal expansion')
        tests+=1
    # Ratio composition with a deliberately substituted midpoint.
    def D(x,y):return 256*y/x
    for j in range(1,13):
        # Algebraic fixture, not measured gauge data.
        a,b,c=[F(1,(2**k)**8*(j+k)**2) for k in range(3)]
        require(D(a,b)*D(b,c)==4**8*c/a,'ratio telescope')
        require(D(a,b)*D(2*b,c)!=4**8*c/a,'midpoint substitution')
    return dict(compact_prism=compact,weak_limit_trace=dict(C2=trace[0],C4=trace[1],ratio=trace[2]),
                ward_incidence_pairs=pairs,wick_pair_counts=mult,
                bilocal_polynomial_controls=tests,matched_midpoint_controls=12,
                scope='finite SU(2) prism and comparison formulas only')

PRISM = {'check_m3_compact_two_distance.py': '"""Two physical separations on one compact SU(2) prism, with certified controls."""\nfrom collections import defaultdict, deque\nfrom fractions import Fraction as F\nfrom itertools import combinations, product\nfrom math import comb\nimport json\n\nfrom check_m3_path_coefficient import Ladder\n\n\ndef prism_graph():\n    faces = {}\n    around = defaultdict(set)\n    vertex_set = set(product(range(2), range(2), range(5)))\n\n    def step(x, direction):\n        return tuple(v + int(i == direction) for i, v in enumerate(x))\n\n    for vertex in sorted(vertex_set):\n        for i, j in combinations(range(3), 2):\n            if step(step(vertex, i), j) not in vertex_set:\n                continue\n            face = (vertex, i, j)\n            edges = {(vertex, i), (vertex, j), (step(vertex, i), j), (step(vertex, j), i)}\n            faces[face] = edges\n            for edge in edges:\n                around[edge].add(face)\n    start = ((0, 0, 0), 0, 1)\n    distance, count = {start: 0}, {start: 1}\n    queue = deque([start])\n    while queue:\n        face = queue.popleft()\n        for neighbor in set().union(*(around[edge] for edge in faces[face])) - {face}:\n            if neighbor not in distance:\n                distance[neighbor] = distance[face] + 1\n                count[neighbor] = 0\n                queue.append(neighbor)\n            if distance[neighbor] == distance[face] + 1:\n                count[neighbor] += count[face]\n    return len(faces), [(distance[((0, 0, z), 0, 1)], count[((0, 0, z), 0, 1)]) for z in (2, 4)]\n\n\ndef outward(interval, places=12):\n    def decimal(integer):\n        top, bottom = divmod(integer, 10**places)\n        return f"{top}.{bottom:0{places}d}"\n    low, high = (x*10**places for x in interval)\n    return [decimal(low.numerator//low.denominator),\n            decimal(-(-high.numerator//high.denominator))]\n\n\ndef gaussian_ratio(order=64):\n    # Ignore the common 8^(-1/2) in B^(-1/2), B=4I+path_laplacian.\n    # Apply the positive binomial series for (I-T)^(-1/2) to delta_0,\n    # with T=I-B/8, 0<=T<=I/2.\n    state = [F(1)] + [F(0)]*4\n    result = state[:]\n    for k in range(1, order+1):\n        state = [((F(4 - (1 if i in (0, 4) else 2)) * state[i])\n                  + (state[i-1] if i else 0)\n                  + (state[i+1] if i < 4 else 0)) / 8\n                 for i in range(5)]\n        term = F(comb(2*k,k), 4**k)\n        result = [x + term*y for x,y in zip(result,state)]\n    rem = F(1,2**order)\n    return (256*(result[4]/(result[2]+rem))**2,\n            256*((result[4]+rem)/result[2])**2)\n\n\ndef main():\n    nfaces, routes = prism_graph()\n    assert nfaces == 21 and routes == [(3,4),(5,4)]\n    leads = [(2*d, n*F(Ladder(d+1).run()["coefficient"])) for d,n in routes]\n    radius = F(3,16*nfaces)\n    k = F(1,10**24)\n    M = F(120,49)\n    scaled = []\n    for power, coeff in leads:\n        # Cauchy estimate for the even remainder, divided by k^power.\n        error = M*k**2/(radius**(power+2)*(1-(k/radius)**2))\n        assert 0 < error < coeff/10**8\n        scaled.append((coeff-error,coeff+error))\n    ratio_scaled = (256*scaled[1][0]/scaled[0][1],\n                    256*scaled[1][1]/scaled[0][0])\n    free = gaussian_ratio()\n    assert 0 < ratio_scaled[0] <= ratio_scaled[1] < 1\n    assert F(16,100) < free[0] <= free[1] < F(17,100)\n    print(json.dumps({\n        "prism": [1,1,4],\n        "faces": nfaces,\n        "separations_in_lattice_units": [2,4],\n        "orders_and_leading_coefficients": [[p,str(c)] for p,c in leads],\n        "leading_normalized_ratio_over_k4": str(256*leads[1][1]/leads[0][1]),\n        "analytic_radius": str(radius),\n        "positive_test_k": str(k),\n        "test_ratio_divided_by_k4": outward(ratio_scaled),\n        "weak_coupling_limit_ratio": outward(free),\n    },indent=2))\n\n\nif __name__ == "__main__":\n    main()\n', 'check_m3_path_coefficient.py': '"""Exact connected Wilson-face coefficients for a ladder of faces."""\nfrom collections import defaultdict\nfrom fractions import Fraction as F\nfrom functools import lru_cache\nfrom itertools import product\nimport json\nimport sys\n\nVACUUM = (0, 0)\nONE_HALF = F(1, 2)\nTHREE_QUARTERS = F(3, 4)\n\n\n@lru_cache(None)\ndef population(mask):\n    return bin(mask).count("1")\n\n\nclass Ladder:\n    def __init__(self, length):\n        self.length = length\n        self.maximum = (1,) + (2,) * (length - 2) + (1,)\n        self.vectors = {}\n        self.energies = {}\n\n    @staticmethod\n    @lru_cache(None)\n    def norm(state):\n        occupied, triplets = state\n        shared = occupied & (occupied >> 1)\n        return F(3 ** population(triplets), 4 ** population(shared))\n\n    @staticmethod\n    @lru_cache(None)\n    def electric(state):\n        occupied, triplets = state\n        occupied_rungs = occupied | (occupied << 1)\n        double_rungs = (occupied & (occupied >> 1)) << 1\n        singles = population(occupied_rungs ^ double_rungs)\n        return THREE_QUARTERS * (2 * population(occupied) + singles) + 2 * population(triplets)\n\n    @classmethod\n    @lru_cache(None)\n    def transitions(cls, state, face):\n        occupied, triplets = state\n        bit = 1 << face\n        shared = occupied & (occupied >> 1)\n        target = occupied ^ bit\n        target_shared = target & (target >> 1)\n        if occupied & bit:\n            reduced = (target, triplets & target_shared)\n            return ((reduced, ONE_HALF * cls.norm(state) / cls.norm(reduced)),)\n        new = target_shared ^ shared\n        terms = []\n        new_triplets = new\n        while True:\n            terms.append(((target, triplets | new_triplets), ONE_HALF))\n            if new_triplets == 0:\n                return tuple(terms)\n            new_triplets = (new_triplets - 1) & new\n\n    @staticmethod\n    def indexes(bounds):\n        return product(*(range(top + 1) for top in bounds))\n\n    def ground_series(self):\n        origin = (0,) * self.length\n        self.vectors[origin] = {VACUUM: F(1)}\n        for degree in sorted(self.indexes(self.maximum), key=sum):\n            if degree == origin:\n                continue\n            rhs = defaultdict(F)\n            for face, power in enumerate(degree):\n                if not power:\n                    continue\n                predecessor = degree[:face] + (power - 1,) + degree[face + 1:]\n                for state, coefficient in self.vectors[predecessor].items():\n                    for target, weight in self.transitions(state, face):\n                        rhs[target] += coefficient * weight\n            energy = -rhs.pop(VACUUM, F(0))\n            for shift, coefficient in self.energies.items():\n                if all(i <= j for i, j in zip(shift, degree)):\n                    previous = tuple(j - i for i, j in zip(shift, degree))\n                    for state, value in self.vectors[previous].items():\n                        if state != VACUUM:\n                            rhs[state] += coefficient * value\n            self.vectors[degree] = {\n                state: value / self.electric(state)\n                for state, value in rhs.items() if value\n            }\n            if energy:\n                self.energies[degree] = energy\n\n    @classmethod\n    @lru_cache(None)\n    def observable(cls, state, insertions):\n        if not insertions:\n            return ((state, F(1)),)\n        values = defaultdict(F)\n        for target, weight in cls.transitions(state, insertions[0]):\n            for final, tail in cls.observable(target, insertions[1:]):\n                values[final] += weight * tail\n        return tuple(values.items())\n\n    def expectation_series(self, insertions):\n        result = {}\n        parity = [int(i in insertions) for i in range(self.length)]\n        for degree in product(*(range(p, b + 1, 2) for p, b in zip(parity, self.maximum))):\n            value = F(0)\n            for left in self.indexes(degree):\n                right = tuple(d - i for i, d in zip(left, degree))\n                bra = self.vectors[left]\n                if not bra:\n                    continue\n                for state, amplitude in self.vectors[right].items():\n                    for target, weight in self.observable(state, insertions):\n                        if target in bra:\n                            value += bra[target] * amplitude * weight * self.norm(target)\n            result[degree] = value\n        return result\n\n    @staticmethod\n    def convolution_at(left, right, degree):\n        return sum((value * right.get(tuple(d - i for i, d in zip(power, degree)), 0)\n                    for power, value in left.items()\n                    if all(i <= d for i, d in zip(power, degree))), F(0))\n\n    def run(self):\n        self.ground_series()\n        first = (0,)\n        last = (self.length - 1,)\n        norm = self.expectation_series(())\n        mean_first = self.expectation_series(first)\n        mean_last = self.expectation_series(last)\n        moment = self.expectation_series(first + last)\n\n        def connected(degree):\n            return (self.convolution_at(moment, norm, degree)\n                    - self.convolution_at(mean_first, mean_last, degree))\n\n        controls = 0\n        for degree in moment:\n            if degree != self.maximum:\n                assert connected(degree) == 0, (self.length, degree)\n                controls += 1\n        coefficient = connected(self.maximum)\n        return {\n            "length": self.length,\n            "order": sum(self.maximum),\n            "coefficient": str(coefficient),\n            "approximation": float(coefficient),\n            "zero_lower_parity_coefficients": controls,\n            "ground_series_multi_indices": len(self.vectors),\n            "largest_ground_series_state_count": max(len(v) for v in self.vectors.values()),\n        }\n\n\ndef main():\n    assert Ladder.electric((0b11, 0)) == F(9, 2)\n    assert Ladder.electric((0b11, 1)) == F(13, 2)\n    assert Ladder.norm((0b11, 0)) == F(1, 4)\n    assert Ladder.norm((0b11, 1)) == F(3, 4)\n    lengths = tuple(map(int, sys.argv[1:])) or (2, 3, 4, 7, 8)\n    for length in lengths:\n        result = Ladder(length).run()\n        if length == 2:\n            assert F(result["coefficient"]) == F(1, 2808)\n        print(json.dumps(result), flush=True)\n\n\nif __name__ == "__main__":\n    main()\n', 'check_m3_full_trace_prism.py': 'from fractions import Fraction as F\nfrom itertools import combinations, product\nfrom math import comb\n\ndimensions = (1, 1, 4)\nvertices = set(product(*(range(n+1) for n in dimensions)))\ndef step(v, i):\n    return tuple(x + (j == i) for j, x in enumerate(v))\nlinks = [(v, i) for v in sorted(vertices) for i in range(3) if step(v, i) in vertices]\nfaces = [(v, i, j) for v in sorted(vertices) for i,j in combinations(range(3),2)\n         if step(step(v,i),j) in vertices]\nindex = {link:i for i,link in enumerate(links)}\nD = [{index[v,i]:1, index[step(v,i),j]:1,\n      index[v,j]:-1, index[step(v,j),i]:-1} for v,i,j in faces]\ndef site(z):\n    v = (0,0,z)\n    e = [i for i,(w,axis) in enumerate(links) if v in (w,step(w,axis))]\n    b = [i for i,(w,i0,i1) in enumerate(faces)\n         if v in (w,step(w,i0),step(w,i1),step(step(w,i0),i1))]\n    return e,b\n\ndef gram(rows, size):\n    out = [dict() for _ in range(size)]\n    for row in rows:\n        for i,x in row.items():\n            for j,y in row.items():\n                out[i][j] = out[i].get(j,0) + x*y\n    return [{j:v for j,v in row.items() if v} for row in out]\nD_transpose=[{j:row[i] for j,row in enumerate(D) if i in row} for i in range(len(links))]\nmatrices=(gram(D,len(links)),gram(D_transpose,len(faces)))\nN=160\ncoefficients=[F(comb(2*k,k),48**k) for k in range(N+1)]\nerr=12*F(5,6)**(N+1)\ndef normalized_columns(M, cols, rows):\n    out={}\n    for j in cols:\n        power=[row.get(j,0) for row in M]\n        values=[F(0) for _ in rows]\n        for c in coefficients:\n            values=[v+c*power[i] for i,v in zip(rows,values)]\n            power=[12*x-sum(y*power[z] for z,y in row.items()) for x,row in zip(power,M)]\n        out.update({(i,j):v for i,v in zip(rows,values)})\n    return out\n\ndef evaluate(z):\n    xl,xf=site(0)\n    yl,yf=site(z)\n    assert not set(xl)&set(yl)\n    assert all(i not in D[j] for i in xl for j in yf)\n    assert all(i not in D[j] for i in yl for j in xf)\n    bounds=[]\n    for mat,left,right,w in zip(matrices,(xl,xf),(yl,yf),(F(1,2),F(1,4))):\n        magnitudes=[abs(x) for x in normalized_columns(mat,left,right).values()]\n        bounds.append((F(3,96)*w*w*sum(max(0,x-err)**2 for x in magnitudes),\n                       F(3,96)*w*w*sum((x+err)**2 for x in magnitudes)))\n    return tuple(map(sum,zip(*bounds)))\n\nc2,c4=evaluate(2),evaluate(4)\nratio=(256*c4[0]/c2[1],256*c4[1]/c2[0])\n\nassert len(links) == 36 and len(faces) == 21\nintervals = ((c2,"0.0056385157661","0.0056385157663"),\n             (c4,"0.0000030433444205","0.0000030433444243"),\n             (ratio,"0.13817398123","0.13817398141"))\nfor (actual_low, actual_high), low, high in intervals:\n    assert F(low) <= actual_low <= actual_high <= F(high)\n    print(f"[{low}, {high}]")\n\n'}

def quotient_edges():
    """Two oriented squares. Test descent on all seven links; only center charges.
    Conventional universal-cover center data are model inputs, not inferred here.
    """
    report={}
    for family,ranks in [('A',range(1,17)),('B',range(2,17)),('C',range(3,17)),
                         ('D',range(4,17)),('G',[2]),('F',[4]),('E',[6,7,8])]:
        out=dict(forms=0,charge_pairs=0,descend=0,blocked=0,shared_only_false_accepts=0)
        for n in ranks:
            m=dict(A=n+1,B=2,C=2,D=4,G=1,F=1,E=9-n)[family]
            klein=family=='D' and n%2==0
            Z=range(m)
            groups=([[0],[0,1],[0,2],[0,3],list(Z)] if klein else
                    [list(range(0,m,s)) for s in range(1,m+1) if m%s==0])
            def sub(a,b):return a^b if klein else (a-b)%m
            def phase(a,x):return ((a&x&1)+((a&x)>>1))%2 if klein else (a*x)%m
            for K in groups:
                out['forms']+=1
                def legal(q):return all(phase(q,k)==0 for k in K)
                # Compare a direct independent-link test with face tests.
                count=0
                for a,b in product(Z,repeat=2):
                    edges=(a,sub(0,a),sub(0,a),sub(a,b),b,b,sub(0,b))
                    ok=all(legal(q) for q in edges)
                    require(ok==(legal(a) and legal(b)),'lost outer charge')
                    out['charge_pairs']+=1
                    out['descend' if ok else 'blocked']+=1
                    count+=ok
                    if legal(edges[3]) and not ok:out['shared_only_false_accepts']+=1
                require(count==(m//len(K))**2,'dual order mismatch')
        report[family]=out
    total={k:sum(d[k] for d in report.values()) for k in out}
    require(total['forms']==169 and total['charge_pairs']==7360,'coverage set changed')
    require(total['shared_only_false_accepts']>0,'negative control inactive')
    return dict(families=report,total=total)

def finite_weight_controls():
    """Rational analogue of the density comparison in 5.6, not gauge spectra."""
    count=0
    for weights in [(1,1,1),(1,2,3),(2,5,2),(1,4,16)]:
        for u in product(range(-3,4),repeat=3):
            mu=F(sum(u),3)
            h=F(sum(x*w for x,w in zip(u,weights)),sum(weights))
            flat=sum((x-mu)**2 for x in u)
            var=sum(w*(x-h)**2 for x,w in zip(u,weights))
            require(min(weights)*flat<=var<=max(weights)*flat,'variance comparison')
            count+=1
    return count

def pizza_report():
    return dict(edge_descent=quotient_edges(),weighted_variance_cases=finite_weight_controls(),
                scope='finite graph algebra. No continuum lower bound computed')


LYRICS = [{'id': 'N01',
  'title': 'Vault · recursive return',
  'formula': 'V₀ ≡ “tryx”    Vₙ →ᴾ Pₙ →ᴬ Aₙ → Vₙ₊₁    (n ≥ 0)',
  'lyric': 'Name the take before the downbeat. Hear it, play it, bring the whole take home. The last return gives '
           'the next bar its start.',
  'source': 'TRYX.RH.101626.1808 · Vault check',
  'url': ''},
 {'id': 'N02',
  'title': 'Fourth Witness · Euler’s Zipper',
  'formula': 'QPSR = B    ⇒    S = P⁻¹Q⁻¹BR⁻¹',
  'lyric': 'Bring four loops to one chair. Unwind the first two in reverse, lift the last from the right, and hear '
           'the missing voice.',
  'source': '§1 · based loops in the recorded order',
  'url': ''},
 {'id': 'N03',
  'title': 'One Tension · one square',
  'formula': 'd = g²/(2a)    Eⱼ₊ₖ − Eⱼ ≥ d k(k+2)    (j,k ≥ 0)',
  'lyric': 'Move the whole chord up one seat. The neighbors keep their spacing. Three d is the least that first '
           'step costs.',
  'source': '§2 · SU(2) single plaquette',
  'url': ''},
 {'id': 'N04',
  'title': 'Persistence Candle · centered insertion',
  'formula': 'K = H − E₀I    v = (A − ⟨Ω,AΩ⟩I)Ω    C(u) = ‖exp(−uK/2)v‖²',
  'lyric': 'Tune out the vacuum hum. Give the note half the wait, then square what still rings. Keep the same '
           'clock for the encore.',
  'source': '§§3 and 5 · SC142/144 · normalized vacuum, K ≥ 0, u > 0',
  'url': ''},
 {'id': 'N05',
  'title': 'Zeno · matched physical lag',
  'formula': 'aₙ₊₁ = aₙ/2    u = Nₙ aₙ = (2Nₙ)aₙ₊₁',
  'lyric': 'Twice the ticks, half the beat. Let the two hands land together. Keep the bump, the plane and the '
           'listening seat.',
  'source': 'B08 · L01–L02 · equal space and time spacing in this illustration',
  'url': ''},
 {'id': 'N06',
  'title': 'Pizza Party · graph comparison',
  'formula': 'Δ(G,Γ) ≥ γ(m/M)²',
  'lyric': 'Listen for the softest part against the loudest. Square their ratio. Keep the graph name on the note '
           'you can guarantee.',
  'source': '§5.6 · γ is the kinetic comparison gap and m,M bound the positive ground state on this graph',
  'url': ''},
 {'id': 'M01',
  'title': 'P=NP · independent readings',
  'formula': 'q₁(u) = ⟨u,Hu⟩ = q₂(u)    q₂(u) = d Σ n(n+2)|uₙ|² + t Σ |uₙ₊₁−uₙ|²',
  'lyric': 'One player reads the matrix. One counts steps between the notes. Change a coefficient where it sounds '
           'and listen for the split.',
  'source': '§§1–2 and 4 · difference sum starts at −1 with u₋₁ = 0',
  'url': ''},
 {'id': 'M02',
  'title': 'Collatz · addressed return',
  'formula': 'Sᵏeₙ = eₙ₊ₖ    (S*)ᵏSᵏ = I    Sᵏ(S*)ᵏ = I − P[0,k)',
  'lyric': 'Mark the seat you left. Walk back the same number. On the reverse trip, count the empty chairs at the '
           'front.',
  'source': '§2 · P[0,k) projects onto the first k basis vectors',
  'url': ''},
 {'id': 'M03',
  'title': 'Navier–Stokes · signed remainder',
  'formula': 'q(Sᵏu) − q(u) − d k(k+2)‖u‖² = 2dk Σ n|uₙ|²',
  'lyric': 'Let both neighbors move together. Their difference holds its pitch. After the fixed cost, keep every '
           'overtone on the bill.',
  'source': '§2 · exact shift identity for the one-cell form',
  'url': ''},
 {'id': 'M04',
  'title': 'Riemann · interval reading',
  'formula': 'Eᵢ ∈ [Lᵢ,Uᵢ]    ⇒    L₁−U₀ ≤ E₁−E₀ ≤ U₁−L₀',
  'lyric': 'For the narrowest gap, lean the two notes inward. For the widest, lean them out. Keep both edges on '
           'the page.',
  'source': '§4 · enclosure arithmetic for certified eigenvalue intervals',
  'url': ''},
 {'id': 'I01',
  'title': 'Persistence Candle • static energy circulation',
  'formula': 'In SI vacuum, S = E × B / μ₀. The balance ∂ₜw + div S = −J·E permits a stationary, source-free '
             'region with div S = 0 and S ≠ 0. A charge and a magnet illustrate circulating flux. This extends the '
             'existing Maxwell entry with its static example.',
  'lyric': 'The meter holds steady while power turns the corner. Listen around the magnet for the current of '
           'energy.',
  'source': 'Feynman, Leighton & Sands · II, §27, Fig. 27–6',
  'url': 'https://www.feynmanlectures.caltech.edu/II_27.html'},
 {'id': 'I02',
  'title': 'Rukic mirror • centered dipole',
  'formula': 'B(r) = μ₀[3(m·r̂)r̂ − m]/(4πr³) for an ideal dipole away from the origin. For a localized real '
             'source this is the dipole approximation. Under inversion B is even. A centered Coulomb field is odd. '
             'On the equator m·r̂ = 0.',
  'lyric': 'Cross the center. The dipole keeps its direction, the charge field turns around. At the equator the '
           'radial term goes quiet.',
  'source': 'University of Wisconsin · Physics 322, magnetic dipole field',
  'url': 'https://pages.physics.wisc.edu/~djchung/phys322/322-2026S-midterm2-formula-sheet.pdf#page=5'},
 {'id': 'I03',
  'title': 'Fourth Witness • Yang–Mills energy flow',
  'formula': 'Use c = 1, canonical kinetic normalization and an orthonormal color basis. Energy density w = ½ Σₐ '
             '(|Eᵃ|² + |Bᵃ|²). Energy flux j = Σₐ Eᵃ × Bᵃ. With an overall kinetic prefactor, multiply both by it. '
             'Contract color before taking a magnitude. Local gauge rotations preserve the color inner product.',
  'lyric': 'Pair each electric voice with its magnetic partner. Mix the colors first. Read the strength of the '
           'chord after they meet.',
  'source': 'University of Cincinnati · Yang–Mills Fields, (4.3.6–8)',
  'url': 'https://homepages.uc.edu/~vazct/lectures/claf.pdf#page=141'},
 {'id': 'I04',
  'title': 'Euler’s Zipper • matched spectral matrix',
  'formula': 'Cᵢⱼ(u) = Σₙ exp(−u Eₙ) ψₙᵢ ψₙⱼ* in a positive transfer representation, with vacuum energy '
             'subtracted. Center each insertion. Use the same vacuum, generator, time units and lag for all '
             'entries. A continuous spectrum requires an integral.',
  'lyric': 'Start the ensemble on one clock. Each energy fades at its own rate. The off-diagonal voices remember '
           'who played together.',
  'source': 'Blossier et al. · Eq. (2.1), arXiv:0902.1265',
  'url': 'https://arxiv.org/pdf/0902.1265#page=3'},
 {'id': 'I05',
  'title': 'Eye of Witnesses • spectral projectors',
  'formula': 'For nonnegative self-adjoint K and finite-norm v, μᵥ(I) = ‖1_I(K)v‖² with 1_I denoting the indicator '
             'of the energy set I. Then ⟨v,g(K)v⟩ = ∫ g(E) dμᵥ(E) for bounded Borel g. Disjoint intervals give '
             'additive weights.',
  'lyric': 'Open one band at a time. Weigh the part of the probe that sings there. Join disjoint bands and their '
           'weights add.',
  'source': 'Princeton MAT 520 · spectral calculus',
  'url': 'https://web.math.princeton.edu/~shapiro/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=123'},
 {'id': 'I06',
  'title': 'Perception Candle • gauge-covariant smoothing',
  'formula': 'In the gauge-covariant flow convention ∂ₜBμ = DνGνμ with Bμ(0) = Aμ. Here Bμ is a flowed connection. '
             'Flow time t has units of length squared and differs from physical lag u. Positive flow time '
             'regulates local products under the stated renormalization hypotheses.',
  'lyric': 'Smooth the score at a chosen scale. Keep the stopwatch on its own stand. Flow time carries square '
           'units of length.',
  'source': 'Lüscher & Weisz · arXiv:1101.0963',
  'url': 'https://arxiv.org/abs/1101.0963'},
 {'id': 'I07',
  'title': 'Hamilton • matching the stress tensor',
  'formula': 'At positive flow time form Uμν = GμαᵃGναᵃ − δμν GρσᵃGρσᵃ/4 and ℰ = GρσᵃGρσᵃ/4 in Euclidean '
             'conventions. The small-flow-time construction combines Uμν and the vacuum-subtracted scalar with '
             'separate matching coefficients. A plane component alone does not fix the full tensor.',
  'lyric': 'Give the traceless voice and the vacuum-cleared scalar separate faders. Match them both before calling '
           'the mix complete.',
  'source': 'Suzuki · arXiv:1304.0533',
  'url': 'https://arxiv.org/abs/1304.0533'},
 {'id': 'D01',
  'title': 'S1 • stationary charge and dipole',
  'formula': 'Take q ≠ 0, m ≠ 0 along Y and 0 < b < R. Substitute I02 and E = q r̂/(4πε₀r²) into I01. The radial '
             'term drops out, leaving S = q(m × r̂)/(16π²ε₀r⁵). Thus S·r̂ = 0. The field energy on the fixed shell '
             'is finite and constant. Inversion reverses S.',
  'lyric': 'Let the charge point outward and the magnet set the axis. Power circles the shell. None of it crosses '
           'the sphere.',
  'source': 'Feynman, Leighton & Sands · II, §27, Fig. 27–6',
  'url': 'https://www.feynmanlectures.caltech.edu/II_27.html'},
 {'id': 'D02',
  'title': 'S1 • exact spool calibration',
  'formula': 'Choose a full planar annulus through the dipole axis, b ≤ r ≤ R, and duration T. Its halves have '
             'opposite signed flux. Define G = (T/2) ∫ |S·n| dA. The angular integral of |sin θ| is 4 and ∫[b,R] '
             'r⁻⁴dr = (b⁻³ − R⁻³)/3. Hence G = |q||m|T(b⁻³ − R⁻³)/(24π²ε₀) joules. A concentric sphere instead '
             'gives G = 0.',
  'lyric': 'Cut through the axis. One half sends, one half returns. Count the unsigned crossing once and the spool '
           'keeps the passage.',
  'source': 'Feynman, Leighton & Sands · II, §27, Fig. 27–6',
  'url': 'https://www.feynmanlectures.caltech.edu/II_27.html'},
 {'id': 'D03',
  'title': 'Shield • bound on classical passage',
  'formula': 'I03 gives |j| ≤ Σₐ |Eᵃ||Bᵃ| ≤ w by the triangle inequality and 2xy ≤ x²+y². In SI vacuum |S| ≤ c w. '
             'Consequently G ≤ (c/2) ∫∫Σ w dA dt in SI. This requires a controlled surface integral. A bulk energy '
             'bound alone does not supply it.',
  'lyric': 'Put the shield where the flux crosses. The energy on that surface sets the ceiling for the passage.',
  'source': 'University of Cincinnati · Yang–Mills Fields, (4.3.6–8)',
  'url': 'https://homepages.uc.edu/~vazct/lectures/claf.pdf#page=141'},
 {'id': 'D04-L',
  'title': 'Fourth Witness • scalar cancellation',
  'formula': 'For the same P = 1_[0,R] (K) and T = exp(−uK/2)P, put x = T E°_f Ω, y = T B°_f Ω using the V96 site '
             'shares. Let p = ‖x‖², q = ‖y‖², h = Re⟨x,y⟩. Then h² ≤ pq and ‖x ± y‖² = p + q ± 2h. Equal norms '
             'with h = −p give zero sum and difference norm squared 4p. At f = 1 the vacuum supplies x = −y. Local '
             'weights need their own proof.',
  'lyric': 'Two equal voices can silence the sum. Reverse one lead and the difference rings with four times one '
           'voice’s squared strength.',
  'source': 'TRYX · YM2.3, V66 / V108',
  'url': ''},
 {'id': 'D05-L',
  'title': 'Zeno’s Pizza • exact B08 band enclosure',
  'formula': 'Fix u > 0. Partition [0,Rₐ] into disjoint intervals Iₖ with endpoints lₖ,rₖ. Use left-closed, '
             'right-open intervals and include Rₐ in the last one. For mₖ = μᵥ(Iₖ), monotonicity gives Σ exp(−u '
             'rₖ)mₖ ≤ C_low ≤ Σ exp(−u lₖ)mₖ. With certified weight intervals use the lower weights on the left '
             'and upper weights on the right. Round outward. Never substitute counts of modes for their probe '
             'weights.',
  'lyric': 'Slice the band once at each edge. The right edge gives the softer reading, the left the louder. Carry '
           'the weight with each slice.',
  'source': 'Princeton MAT 520 · spectral calculus',
  'url': 'https://web.math.princeton.edu/~shapiro/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=123'},
 {'id': 'D06-L',
  'title': 'Persistence Candle • uniformity criterion',
  'formula': 'Set W = Σ exp(−u lₖ)mₖ in D05-L. If every band width is ≤ 1/u, then exp(−1)W ≤ C_low ≤ W. Proof: '
             'exp(−u rₖ) ≥ exp(−1) exp(−u lₖ) on every band. Thus for exact masses, uniform boundedness of W and '
             'C_low are equivalent across the intended meshes and boxes. A sufficient input on bands starting at '
             'k/u is mₖ ≤ A(1+k)ᵖ with common A,p ≥ 0, since Σ exp(−k)(1+k)ᵖ converges.',
  'lyric': 'Keep each slice within one inverse lag. The two readings stay within a factor of e, however many '
           'slices you lay down.',
  'source': 'Princeton MAT 520 · spectral calculus',
  'url': 'https://web.math.princeton.edu/~shapiro/PDFs/teaching/MAT520_fall_2024/MAT520_Lecture_Notes.pdf#page=123'}]


def lyric_checks():
    ids = [a['id'] for a in LYRICS]
    require(len(set(ids)) == len(ids) == 23 and all(
        a['formula'] and a['source'] and a['lyric'] for a in LYRICS), 'score inventory')
    # D02 with the positive common prefactor divided out.
    def shell(b, R):
        return F(1, b**3) - F(1, R**3)
    whole = shell(1, 4)
    require(whole == shell(1, 2) + shell(2, 4) == F(63,64), 'annulus split')
    # D04-L on two nonzero, opposed real vectors.
    x, y = (3,4), (-3,-4)
    def dot(a,b):
        return sum(i*j for i,j in zip(a,b))
    p,q,h = dot(x,x),dot(y,y),dot(x,y)
    values = []
    for sign in (1,-1):
        z = [i+sign*j for i,j in zip(x,y)]
        require(dot(z,z) == p+q+2*sign*h, 'signed term')
        values.append(dot(z,z))
    require(values == [0,100] and p+q != values[0], 'cancellation control')
    # u = log(2), atoms at 0,1,2. Bands [0,1), [1,2].
    weights = [2,3,5]
    c = sum(F(w,2**i) for i,w in enumerate(weights))
    lo = F(weights[0],2) + F(sum(weights[1:]),4)
    hi = weights[0] + F(sum(weights[1:]),2)
    require(lo == hi/2 < c < hi and c == F(19,4), 'band enclosure')
    return dict(ids=ids, scope='Finite examples. Formula references are included for reading.',
                normalized_D02=str(whole), D04_squared_sum_difference=values,
                D05_D06_lower_value_upper=list(map(str,(lo,c,hi))))


RETURN_CUES=[
 dict(id='N07',title='Pizza Party · independent lifts',formula='(a,b,a−b) on the center subgroup. Descent requires a = b = 0 there.',
      lyric='Mute the shared string. Now touch each outside string alone. A chord that survives every lift can travel to the quotient.',
      source='§5.6 · two face characters in additive charge notation',url=''),
 dict(id='N08',title='One Tension · vacuum trial',formula='4 − (1/192 + 767/192)/(769/768) = 4/769',
      lyric='Keep the crossing in the mix. Lift the trial voice just above the drone. Measure the space it leaves below the fourth beat.',
      source='§5.7 · periodic SU(2) trial in fundamental-link units',url='')]
# Stage, input, lyric cues, output, Lean declarations, checked scope.
RETURN_CUES.extend([{'id': 'N09', 'title': 'One Tension · recover the boundary', 'formula': 'x₀ = … = xₖ₋₁ = 0    ⇒    M(cutₖ x) = M(x),    M(x) = |x₀|² + Σₙ≥₀ |xₙ₊₁ − xₙ|²', 'lyric': 'Lift the silent bars. Keep the first attack against silence. That first interval belongs to the music.', 'source': '§2.1 · edgeCut and cutForm · k = 0 removes nothing', 'url': ''}, {'id': 'N10', 'title': 'One Tension · variational spacing', 'formula': 'L(j+k) ≥ L(j) + d k(k+2)    ⇒    L(1) − L(0) ≥ 3g²/(2a)', 'lyric': 'Keep the first j tests. Add k silent seats at the front. Every voice that remains pays at least the same step.', 'source': '§2.1 · levelSpacing and oneSquare · positive g and a', 'url': ''}])
EXTENSIONS = ['OneTension.seam', 'OneTension.relocate', 'OneTension.electric', 'OneTension.actualShift', 'OneTension.actualFloor', 'OneTension.boundaryControl', 'OneTension.Analytic.identify', 'OneTension.Analytic.oneSquare', 'OneTension.Analytic.edgeCut', 'OneTension.Analytic.tailSum', 'OneTension.Analytic.cutForm', 'OneTension.Analytic.formFloor', 'OneTension.Analytic.positiveMass', 'OneTension.Analytic.spectralSpacing', 'OneTension.Analytic.trialExists', 'OneTension.Analytic.lowerZero', 'OneTension.Analytic.levelBounded', 'OneTension.Analytic.transfer', 'OneTension.Analytic.levelSpacing', 'OneTension.Analytic.firstGap']
RETURN_CUES.extend([{'id': 'N11', 'title': 'Preparation · ordered polar pair', 'formula': 'r = u² + v²,  h = √(−2 log(r)/r),  pair = (uh, vh)', 'lyric': 'Take the first draw first. Keep its partner for the next coordinate.', 'source': 'Marsaglia and Bray (1964), A Convenient Method for Generating Normal Variables', 'url': 'https://doi.org/10.1137/1006063'}, {'id': 'N12', 'title': 'Interval · certified floor', 'formula': 'p ≤ E₀ ≤ q < r ≤ E₁ ≤ s  ⇒  r − q ≤ E₁ − E₀ ≤ s − p', 'lyric': 'Measure between the nearest edges. The far edges give the ceiling.', 'source': 'YM15.gapInterval · integer grid, scaled by 10¹¹', 'url': 'One_Tension_v1_9.lean'}])
STAGES = [
 ('T1','Freeze preparation','N01 N11','finite_coupling','','Matched occupied and empty preparations'),
 ('T2','Recover the loop','N02 M02','ordered_folds','recover zipper','Address inversion and ordered composition'),
 ('T3','Shift the signed form','M01 M03 N09 N03 N10 M04 N12','spectral','signedEdge shift formShift shiftFloor gapInterval','Signed finite shifts, complex sequences and one-square variational levels'),
 ('T4','Hold the physical lag','N04 N05 I04 I05','spacetime','matchedLag','Scalar comparison and matched tick arithmetic'),
 ('T5','Calibrate the witnesses','I01 I02 D01 D02 D04-L D05-L D06-L','lyrics','signedBalance transportBand','Shell, cancellation and band examples'),
 ('T6','Compare short distances','I03 D03 I06 I07','short_distance','','Ward, prism, Wick and composition controls'),
 ('T7','Address the group','N07', 'finite_coverage','','Finite rank and center checks'),
 ('T8','Test descent','N06','pizza','','Quotient and weighted variance examples'),
 ('T9','Challenge the floor','N08','adversarial','independentFloor twoSquares trialArithmetic periodicTrial','Three finite controls and return to the recorded input')]
def packets():
    index={a['id']:a for a in LYRICS+RETURN_CUES}
    seq=[]
    for i,(stage,title,cues,key,decl,scope) in enumerate(STAGES):
        require(stage=='T'+str(i+1), 'stage order')
        seq.append(dict(stage=stage,role=('V','P','A')[i%3],title=title,
                        cues=cues.split(),output=key,lean=['YM15.'+n for n in decl.split()]+(EXTENSIONS if stage=='T3' else []),scope=scope))
    ids=[x for p in seq for x in p['cues']]
    require(sorted(ids)==sorted(index) and len(index)==29,'lyric coverage')
    return seq

def adversarial():
    from itertools import combinations
    # A1. Product spectrum check for two levels per cell.
    levels=[min(sum(s) for s in product([0,1],repeat=n) if any(s)) for n in range(1,10)]
    require(levels==[1]*9, 'independent excitation')
    # A2. Two squares. Twice-spin k runs over the shared-edge channels.
    def C(n): return F(n*(n+2),3)
    modes2=sorted(3*C(i)+3*C(j)+C(k) for i,j in product(range(6),repeat=2)
                  for k in range(abs(i-j),i+j+1,2))
    require(modes2[:4]==[0,4,4,6], 'two-square channels')
    lower=modes2[1]-2*F(1,4)
    require(lower==F(7,2),'two-square units')
    # A3. Periodic three-dimensional spatial slice.
    V=list(product(range(4),repeat=3))
    def step(x,i): return tuple((y+(j==i))%4 for j,y in enumerate(x))
    E={(x,step(x,i)) for x in V for i in range(3)}
    P=[frozenset((y,step(y,j)) for y,j in [(x,i),(x,k),(step(x,i),k),(step(x,k),i)])
       for x in V for i,k in combinations(range(3),2)]
    faces=set(P)
    require(len(faces)==len(E)==len(P)==192 and all(len(f)==4 and f<=E for f in P),'face addresses')
    require(all(sum(e in f for f in P)==4 for e in E),'incidence')
    require(len({frozenset(e) for e in E})==192 and all(sum(x)%2!=sum(y)%2 for x,y in E),'girth')
    require(all((x^y) not in faces for x,y in combinations(P,2)), 'center parity')
    s,b,t=F(len(P),4),F(1,48),F(1,192)
    norm=1+t*t*s
    kinetic=4*t*t*s
    magnetic=4*norm-2*b*t*s
    gap=4-(kinetic+magnetic)/norm
    require(gap==F(4,769)==(2*b*t*s-4*t*t*s)/norm, 'trial quotient')
    require((2+gap)**2<4+b*b*s,'optimized trial')
    require(4-(kinetic+4*norm)/norm<0, 'cross-term mutation escaped')
    return dict(independent_unit_gaps=levels,two_square_bound=str(lower),
                periodic=dict(vertices=len(V),links=len(E),faces=len(P),b=str(b),t=str(t),
                              norm_squared=str(norm),kinetic=str(kinetic),magnetic=str(magnetic),
                              floor=str(gap),optimized='sqrt(4+1/48)-2',deleted_cross_term_rejected=True),
                scope='Finite SU(2) controls in fundamental-link units. Analytic inputs are listed in the score.')

def verify_lean(seq):
    import shutil, re
    f=Path(__file__).with_name('One_Tension_v1_9.lean')
    require(f.is_file() and shutil.which('lean'), 'Place the Lean file beside this script and put lean on PATH')
    version=subprocess.check_output(['lean','--version'],text=True).strip()
    process=subprocess.run(['lean','-DwarningAsError=true',f.name],cwd=str(f.parent),text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    require(process.returncode==0,process.stdout)
    log=process.stdout
    names=[n for p in seq for n in p['lean']]
    declarations=re.findall(r'^theorem (\w+)',f.read_text(),re.M)
    require(len(names)==34 and sorted(n.split('.')[-1] for n in names)==sorted(declarations),'Lean declaration coverage')
    lines=[line for line in log.splitlines() if line.startswith("'")]
    require(sorted(names)==sorted(line.split("'")[1] for line in lines),'missing axiom report')
    for line in lines:
        if 'does not depend on any axioms' in line: continue
        deps=line.split('[')[1].split(']')[0].split(', ')
        require(set(deps)<={'propext','Classical.choice','Quot.sound'}, 'unexpected dependency')
    return dict(compiler=version,command='lean -DwarningAsError=true '+f.name,axiom_reports=lines,
                declarations=len(names),status='PASS')

def campaign_scope(md):
    import re
    section=md.split('## 6 · One verdict per original campaign')[1].split('## 7 ·')[0]
    rows=[line for line in section.splitlines() if line.startswith('| Q1.')]
    ids=[row.split()[1] for row in rows]
    require(ids==['Q1.'+i for i in 'abcdef'], 'Q1 heading drift')
    require('**Does Q1 require a separate proof of confinement? No.**' in section,
            'missing ledger answer')
    require(all('confinement' not in row.lower() for row in rows), 'confinement entered scoring')
    return dict(headings=ids,confinement_required=False,source='V116 and Jaffe-Witten review item 5',
                scope='Document consistency only')

PAPER_MAP = [{'result': 'Proposition 1', 'page': 10, 'stage': 'T2', 'output': 'ordered_folds', 'relation': 'X = L⁻¹BR⁻¹', 'evidence': '§1. Ordered cancellation requires a common frame. The fold count tests recovery. Lean checks zipper cancellation.'}, {'result': 'Lemma 1', 'page': 12, 'stage': 'T3', 'output': 'spectral', 'relation': 'Shift cost = dk(k+2) times norm squared plus the first-moment term', 'evidence': '§2. The magnetic differences move together. Lean checks the shift identities and the form bound.'}, {'result': 'Theorem 1', 'page': 12, 'stage': 'T3', 'output': 'spectral', 'relation': 'E(j+k) − E(j) ≥ dk(k+2)', 'evidence': '§2.1. Lean proves levelSpacing and oneSquare for variational levels. The paper identifies the Hamiltonian spectrum.'}, {'result': 'Corollary 1', 'page': 14, 'stage': 'T3', 'output': 'spectral', 'relation': 'C(T) − C(2T) > 0', 'evidence': '§3. The centered loop has nonzero excited weight. The interval alone cannot certify this overlap.'}, {'result': 'Proposition 2', 'page': 14, 'stage': 'T3', 'output': 'spectral', 'relation': 'Count below x between two finite inertias', 'evidence': '§4. The driver checks both counts at four endpoints per coupling. Lean checks interval subtraction only.'}, {'result': 'Proposition 3', 'page': 16, 'stage': 'T4', 'output': 'spacetime', 'relation': 'Scalar threshold = least species mass', 'evidence': '§5.1. The sector proof supplies the lower bound. The packet check illustrates a scalar model.'}, {'result': 'Corollary 2', 'page': 16, 'stage': 'T4', 'output': 'spacetime', 'relation': 'C(1) − C(2) ≥ 3/16', 'evidence': '§5.3. The tent support gives the bound. Quadrature estimates the drop.'}, {'result': 'Proposition 4', 'page': 17, 'stage': 'T4', 'output': 'spacetime', 'relation': 'A fixed positive eigenvalue cannot map to a threshold without an eigenvector', 'evidence': '§5.4. The written spectral obstruction concerns unchanged time evolution. No executable identification is claimed.'}, {'result': 'Proposition 5', 'page': 19, 'stage': 'T5', 'output': 'lyrics', 'relation': 'exp(T times band width) ≤ e', 'evidence': '§5.5 and the T5 band estimates. Numerical brackets test the inequality on sample bands.'}, {'result': 'Proposition 6', 'page': 20, 'stage': 'T6', 'output': 'short_distance', 'relation': 'Sum of site energies = H', 'evidence': '§5.5. Half-link and quarter-face weights give the identity. The incidence check tests the mixed signs.'}, {'result': 'Theorem 2', 'page': 23, 'stage': 'T7', 'output': 'finite_coverage', 'relation': 'Graph gap bounded below by weighted variance comparison', 'evidence': '§5.6. The proof needs compactness and a positive ground state. The center scan tests group cases. T8 tests finite variance examples.'}, {'result': 'Proposition 7', 'page': 24, 'stage': 'T8', 'output': 'pizza', 'relation': 'Quotient gap ≥ cover gap for the pulled-back potential', 'evidence': '§5.6. Independent changes of lift restrict the trial space. The descent check exercises finite examples.'}, {'result': 'Proposition 8', 'page': 25, 'stage': 'T9', 'output': 'adversarial', 'relation': 'Two-square gap ≥ 7/2 at b = 1/4', 'evidence': '§5.7 A2. The cycle argument goes beyond the scan. Lean checks the implication from the supplied energy bounds.'}, {'result': 'Proposition 9', 'page': 26, 'stage': 'T9', 'output': 'adversarial', 'relation': 'Periodic gap ≥ 4/769', 'evidence': '§5.7 A3. Lean checks rational trial arithmetic. Python checks that optimization improves the bound at this fixed volume.'}]
PAPER_TABLE = '| Paper result | Stage and receipt field | Relation | What supports the claim |\n|---|---|---|---|\n| [Proposition 1 · p. 10](../Extended_Duration_Fields_Preprint_v1.pdf#page=10) | T2 · `ordered_folds` | X = L⁻¹BR⁻¹ | §1. Ordered cancellation requires a common frame. The fold count tests recovery. Lean checks zipper cancellation. |\n| [Lemma 1 · p. 12](../Extended_Duration_Fields_Preprint_v1.pdf#page=12) | T3 · `spectral` | Shift cost = dk(k+2) times norm squared plus the first-moment term | §2. The magnetic differences move together. Lean checks the shift identities and the form bound. |\n| [Theorem 1 · p. 12](../Extended_Duration_Fields_Preprint_v1.pdf#page=12) | T3 · `spectral` | E(j+k) − E(j) ≥ dk(k+2) | §2.1. Lean proves levelSpacing and oneSquare for variational levels. The paper identifies the Hamiltonian spectrum. |\n| [Corollary 1 · p. 14](../Extended_Duration_Fields_Preprint_v1.pdf#page=14) | T3 · `spectral` | C(T) − C(2T) > 0 | §3. The centered loop has nonzero excited weight. The interval alone cannot certify this overlap. |\n| [Proposition 2 · p. 14](../Extended_Duration_Fields_Preprint_v1.pdf#page=14) | T3 · `spectral` | Count below x between two finite inertias | §4. The driver checks both counts at four endpoints per coupling. Lean checks interval subtraction only. |\n| [Proposition 3 · p. 16](../Extended_Duration_Fields_Preprint_v1.pdf#page=16) | T4 · `spacetime` | Scalar threshold = least species mass | §5.1. The sector proof supplies the lower bound. The packet check illustrates a scalar model. |\n| [Corollary 2 · p. 16](../Extended_Duration_Fields_Preprint_v1.pdf#page=16) | T4 · `spacetime` | C(1) − C(2) ≥ 3/16 | §5.3. The tent support gives the bound. Quadrature estimates the drop. |\n| [Proposition 4 · p. 17](../Extended_Duration_Fields_Preprint_v1.pdf#page=17) | T4 · `spacetime` | A fixed positive eigenvalue cannot map to a threshold without an eigenvector | §5.4. The written spectral obstruction concerns unchanged time evolution. No executable identification is claimed. |\n| [Proposition 5 · p. 19](../Extended_Duration_Fields_Preprint_v1.pdf#page=19) | T5 · `lyrics` | exp(T times band width) ≤ e | §5.5 and the T5 band estimates. Numerical brackets test the inequality on sample bands. |\n| [Proposition 6 · p. 20](../Extended_Duration_Fields_Preprint_v1.pdf#page=20) | T6 · `short_distance` | Sum of site energies = H | §5.5. Half-link and quarter-face weights give the identity. The incidence check tests the mixed signs. |\n| [Theorem 2 · p. 23](../Extended_Duration_Fields_Preprint_v1.pdf#page=23) | T7 · `finite_coverage` | Graph gap bounded below by weighted variance comparison | §5.6. The proof needs compactness and a positive ground state. The center scan tests group cases. T8 tests finite variance examples. |\n| [Proposition 7 · p. 24](../Extended_Duration_Fields_Preprint_v1.pdf#page=24) | T8 · `pizza` | Quotient gap ≥ cover gap for the pulled-back potential | §5.6. Independent changes of lift restrict the trial space. The descent check exercises finite examples. |\n| [Proposition 8 · p. 25](../Extended_Duration_Fields_Preprint_v1.pdf#page=25) | T9 · `adversarial` | Two-square gap ≥ 7/2 at b = 1/4 | §5.7 A2. The cycle argument goes beyond the scan. Lean checks the implication from the supplied energy bounds. |\n| [Proposition 9 · p. 26](../Extended_Duration_Fields_Preprint_v1.pdf#page=26) | T9 · `adversarial` | Periodic gap ≥ 4/769 | §5.7 A3. Lean checks rational trial arithmetic. Python checks that optimization improves the bound at this fixed volume. |'
def check_map(md,seq,result):
    require(md.count(PAPER_TABLE)==1,'paper table changed')
    entries={p['stage']:p['output'] for p in seq}
    require(len(PAPER_MAP)==len({x['result'] for x in PAPER_MAP})==14,'paper result count')
    for x in PAPER_MAP:
        require(entries[x['stage']]==x['output'] and x['output'] in result,'paper output mismatch')
    unit=[x for x in result['spectral']['enclosures'] if x['g']==x['a']=='1']
    require(len(unit)==1 and unit[0]['gap']==['3.26909918549','3.26909918555'],'unit interval')
    require(all(n in md for k in ('ground','first','gap') for n in unit[0][k]),'endpoint absent')
    for page in [38,39,41,43]:
        require('Extended_Duration_Fields_Preprint_v1.pdf#page='+str(page)+')' in md,'experiment page')
    return PAPER_MAP

def score_check(seq):
    import re
    md=Path(__file__).with_name('One_Tension_Mathic_v1_9.md').read_text()
    ids=re.findall(r'^### Lyric (\S+) ·',md,re.M)
    require(ids==[c for p in seq for c in p['cues']], 'lyric order')
    index={a['id']:a for a in LYRICS+RETURN_CUES}
    for p in seq:
        block=md.split('## '+p['stage']+' · '+p['title']+'\n')[1].split('\n## ')[0]
        require(p['output'] in block and all((chr(96)+n+chr(96)) in block for n in p['lean']), 'stage map')
        for c in p['cues']:
            line=block.split('### Lyric '+c+' · ')[1].split('### Lyric ')[0]
            require(all(index[c][k] in line for k in ('title','lyric','formula','source','url')),'score drift '+c)
    return len(ids)

BASELINE = '[["T1","finite_coupling",{"rejected":{"changed fold":"fold replay mismatch","equal-valued replacement":"native event or orientation mismatch","missing empty":"missing empty receipt","missing receiver":"missing receiver receipt","override":"native paired receipt required; operator override rejected"},"valid":{"core":{"empty_event":"ZX/empty-1","event":"ZX/occupied-1","native_zipper":{"empty_origin":"ZX/empty-1","joined_ratio":"1","ordinal_offsets":[-3,-2,-1,0],"step_ratios":["4","1/2","1/2"],"zx_origin":"ZX/occupied-1"},"path":["1","4","2","1"],"status":"VERIFIED"},"criterion":"finite declared center coupling at 40/A/1","readings":{"empty":{"event":"ZX/empty-1","expected":-0.031942186142915,"gauge_rotated":-0.03194218614291457,"measured":-0.03194218614291447,"passed":true},"receiver":{"event":"ZX/occupied-1","expected":0.031942186142915,"gauge_rotated":0.03194218614291457,"measured":0.03194218614291447,"passed":true}},"verdict":"PASS"}}],["T2","ordered_folds",5461],["T3","spectral",{"controls":{"coupling_change_detected":true,"omitted_nonzero_remainders_detected":7440,"seam_deletion_detected":true,"signed_shifts":7488},"enclosures":[{"a":"1","first":["6.79261074245","6.79261074248"],"g":"2/5","gap":["3.89784157471","3.89784157477"],"ground":["2.89476916771","2.89476916774"],"one_tension_floor":"6/25","retained_modes":[45,45]},{"a":"1","first":["6.94860611542","6.94860611545"],"g":"1/5","gap":["3.97487026658","3.97487026664"],"ground":["2.97373584881","2.97373584884"],"one_tension_floor":"3/50","retained_modes":[90,90]},{"a":"1","first":["6.98717858707","6.98717858710"],"g":"1/10","gap":["3.99374196734","3.99374196740"],"ground":["2.99343661970","2.99343661973"],"one_tension_floor":"3/200","retained_modes":[180,180]},{"a":"1","first":["6.99679631916","6.99679631919"],"g":"1/20","gap":["3.99843699910","3.99843699916"],"ground":["2.99835932003","2.99835932006"],"one_tension_floor":"3/800","retained_modes":[720,720]},{"a":"1","first":["5.60233546760","5.60233546763"],"g":"1","gap":["3.26909918549","3.26909918555"],"ground":["2.33323628208","2.33323628211"],"one_tension_floor":"3/2","retained_modes":[18,18]}],"scope":"one open SU(2) plaquette, all character levels"}],["T4","spacetime",{"analytic_gap":"log(p_min)","dropped_two_particle_path_commutator":-1,"dyadic_folds":1023,"exact_CCR_cases":4608,"example_label_prime":2,"full_commutator":1,"packet_difference_lower_bound":"3/16","quadrature":[{"C1":0.5,"C2":0.25,"D":0.25,"mesh":"1/1","nodes":1,"norm2_before_normalizing":"1"},{"C1":0.4628011579022254,"C2":0.21501523659153673,"D":0.2477859213106887,"mesh":"1/2","nodes":27,"norm2_before_normalizing":"27/64"},{"C1":0.45751354935346933,"C2":0.2102340958758933,"D":0.24727945347757602,"mesh":"1/4","nodes":343,"norm2_before_normalizing":"1331/4096"},{"C1":0.456458964362018,"C2":0.2092793872131755,"D":0.2471795771488425,"mesh":"1/8","nodes":3375,"norm2_before_normalizing":"79507/262144"},{"C1":0.4562126057050636,"C2":0.20905570555497818,"D":0.24715690015008543,"mesh":"1/16","nodes":29791,"norm2_before_normalizing":"5000211/16777216"},{"C1":0.4561521099788815,"C2":0.20900072670431524,"D":0.24715138327456626,"mesh":"1/32","nodes":250047,"norm2_before_normalizing":"318611987/1073741824"},{"C1":0.45613705464482046,"C2":0.20898704092327508,"D":0.24715001372154538,"mesh":"1/64","nodes":2048383,"norm2_before_normalizing":"20368783891/68719476736"}],"scope":"SC106-108 comparison field on R^1,3, free scalar Fock","shell_boosts":343}],["T5","lyrics",{"D04_squared_sum_difference":[0,100],"D05_D06_lower_value_upper":["3","19/4","6"],"ids":["N01","N02","N03","N04","N05","N06","M01","M02","M03","M04","I01","I02","I03","I04","I05","I06","I07","D01","D02","D03","D04-L","D05-L","D06-L"],"normalized_D02":"63/64","scope":"Finite examples. Formula references are included for reading."}],["T6","short_distance",{"bilocal_polynomial_controls":625,"compact_prism":{"analytic_radius":"1/112","faces":21,"leading_normalized_ratio_over_k4":"77819042436536823504841914568477/9318249195598904855593479612807375","orders_and_leading_coefficients":[[6,"60438323/2513972190412800"],[10,"77819042436536823504841914568477/99225283787481250268252274534116150476800000"]],"positive_test_k":"1/1000000000000000000000000","prism":[1,1,4],"separations_in_lattice_units":[2,4],"test_ratio_divided_by_k4":["0.008351251485","0.008351251486"],"weak_coupling_limit_ratio":["0.160743745032","0.160743745033"]},"matched_midpoint_controls":12,"scope":"finite SU(2) prism and comparison formulas only","ward_incidence_pairs":84,"weak_limit_trace":{"C2":["0.0056385157661","0.0056385157663"],"C4":["0.0000030433444205","0.0000030433444243"],"ratio":["0.13817398123","0.13817398141"]},"wick_pair_counts":[2,8,24,1728]}],["T7","finite_coverage",{"anchored_classes":195,"center_cases":169,"directional_counts":[4151,4746,4751,4755],"pairs":7360,"rejected":407}],["T8","pizza",{"edge_descent":{"families":{"A":{"blocked":4140,"charge_pairs":6251,"descend":2111,"forms":51,"shared_only_false_accepts":658},"B":{"blocked":45,"charge_pairs":120,"descend":75,"forms":30,"shared_only_false_accepts":15},"C":{"blocked":42,"charge_pairs":112,"descend":70,"forms":28,"shared_only_false_accepts":14},"D":{"blocked":519,"charge_pairs":848,"descend":329,"forms":53,"shared_only_false_accepts":147},"E":{"blocked":11,"charge_pairs":27,"descend":16,"forms":5,"shared_only_false_accepts":3},"F":{"blocked":0,"charge_pairs":1,"descend":1,"forms":1,"shared_only_false_accepts":0},"G":{"blocked":0,"charge_pairs":1,"descend":1,"forms":1,"shared_only_false_accepts":0}},"total":{"blocked":4757,"charge_pairs":7360,"descend":2603,"forms":169,"shared_only_false_accepts":837}},"scope":"finite graph algebra. No continuum lower bound computed","weighted_variance_cases":1372}],["T9","adversarial",{"independent_unit_gaps":[1,1,1,1,1,1,1,1,1],"periodic":{"b":"1/48","deleted_cross_term_rejected":true,"faces":192,"floor":"4/769","kinetic":"1/192","links":192,"magnetic":"767/192","norm_squared":"769/768","optimized":"sqrt(4+1/48)-2","t":"1/192","vertices":64},"scope":"Finite SU(2) controls in fundamental-link units. Analytic inputs are listed in the score.","two_square_bound":"7/2"}]]'

def parent_match(stage,body,expected):
    if stage!='T1':
        return body==expected
    # Keep all readings intact. Only four measured binary64 fields admit roundoff.
    copy=json.loads(json.dumps(body,allow_nan=False))
    errors=[]
    for arm in ('empty','receiver'):
        for key in ('measured','gauge_rotated'):
            actual=copy['valid']['readings'][arm]
            reference=expected['valid']['readings'][arm][key]
            if type(actual[key]) is not float: return False
            errors.append(abs(actual[key]-reference))
            del actual[key]
    reference=json.loads(json.dumps(expected))
    for arm in ('empty','receiver'):
        for key in ('measured','gauge_rotated'):
            del reference['valid']['readings'][arm][key]
    return max(errors)<=1e-14 and copy==reference

def vault_return(seq,runs,result):
    # Independent baseline used only after calculation. Keep the full accepted
    # prior tuple on every recursive call. No numerical output feeds another model.
    parent=json.loads(BASELINE)
    def admit(history):
        for i,(stage,key,body) in enumerate(history):
            require((stage,key)==tuple(parent[i][:2]), 'address mismatch at '+stage)
            require(parent_match(stage,body,parent[i][2]), 'result mismatch at '+stage)
    def recur(history):
        admit(history)
        n=len(history)
        if n==len(seq):
            return history
        p=seq[n]
        key=p['output']
        require([p['stage'],key]==parent[n][:2], 'Vault stage mismatch')
        raw=runs[n]()
        body=json.loads(json.dumps(raw,allow_nan=False))
        nxt=history+((p['stage'],key,body),)
        admit(nxt)
        p['return']=dict(V='V'+str(n),P=p['stage'],A=key,next_V='V'+str(n+1),
                         retained=[row[0] for row in nxt],parent_match=True)
        p['status']='PASS'
        return recur(nxt)
    require(len(seq)==len(runs)==len(parent)==9,'incomplete return')
    packet=recur(())
    result.update({key:body for _,key,body in packet})
    # Decode the serialized result and demand the same order, identity and data.
    rebuilt=tuple((p['stage'],p['output'],result[p['output']]) for p in seq)
    require(packet==rebuilt,'recovery mismatch')
    bad=[packet[::-1],packet[:1]+packet[:1]+packet[2:],
         packet[:-1]+((packet[-1][0],packet[-1][1],None),),packet[:-1]]
    for mutation in bad:
        try:
            require(len(mutation)==9,'lost stage')
            admit(mutation)
        except ValueError:
            continue
        raise ValueError('corrupt return accepted')
    result['vault']=dict(V0='tryx',parent='YM-N-1.8',matched_outputs=9,
                         recovered=[key for _,key,_ in rebuilt],
                         rejected=['reversed order','duplicate address','missing body','lost final stage'],
                         final='V9',status='PASS')

def replay19(result,verify):
    seq=packets()
    runs=[replay_preparation,zipper,spectral_report,spacetime_report,lyric_checks,
          short_distance_report,coverage,pizza_report,adversarial]
    checks=repair_checks()
    vault_return(seq,runs,result)
    current=result['finite_coupling']
    prior=json.loads(BASELINE)[0][2]
    def readings(x):return x['valid']['readings']
    checks['T1_max_absolute_delta']=max(abs(readings(current)[a][k]-readings(prior)[a][k])
        for a in ('empty','receiver') for k in ('measured','gauge_rotated'))
    for key in ('measured','expected'):
        bad=json.loads(json.dumps(current))
        readings(bad)['receiver'][key]+=1e-13
        require(not parent_match('T1',bad,prior),'T1 mutation accepted')
    checks.update(T1_vault_tolerance=1e-14,T1_mutations_rejected=['measurement','target'],
                  T1_normal_reference_samples=6)
    result['repair_checks']=checks
    result['execution']=seq
    result['score_cues']=[c for p in seq for c in p['cues']]
    result['canonical_score']='One_Tension_Mathic_v1_9.md'
    result['parent']='YM-N-1.8'
    result['scope']='Confinement is outside the six Q1 acceptance headings. PASS concerns executed controls. See section 6 for separate campaign judgments.'
    result['lean_rerun']=verify
    if verify:
        result['paper_map']=check_map(Path(__file__).with_name(result['canonical_score']).read_text(),seq,result)
        result['matched_lyrics']=score_check(seq)
        result['campaign_scope']=campaign_scope(Path(__file__).with_name('One_Tension_Mathic_v1_9.md').read_text())
        result['lean']=verify_lean(seq)
    result['status']='PASS_WITHIN_DECLARED_SCOPE' 


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--spectral',action='store_true')
    modes.add_argument('--continuum',action='store_true')
    modes.add_argument('--short-distance',action='store_true')
    modes.add_argument('--pizza',action='store_true')
    modes.add_argument('--lyrics', action='store_true', help='Print the annotated score without running tests')
    modes.add_argument('--verify',action='store_true',help='Also check companion score and compile Lean')
    args=parser.parse_args()
    if args.lyrics:
        index={a['id']:a for a in LYRICS+RETURN_CUES}
        for p in packets():
            print(p['stage'],p['title'],p['output'])
            for c in p['cues']:
                a=index[c]
                print(c,a['title'])
                print(a['formula'])
                print('>',a['lyric'])
                print(a['source'],a['url'],end='\n\n')
        return
    result={'version':'YM-N-1.9'}
    if not (args.spectral or args.continuum or args.pizza or args.short_distance):
        replay19(result,args.verify)
        print(json.dumps(result,indent=2,sort_keys=True))
        return
    if args.pizza:
        result.update(pizza=pizza_report(),finite_coverage=coverage(),ordered_folds=zipper())
        print(json.dumps(result,indent=2,sort_keys=True))
        return
    if args.short_distance:
        result['short_distance']=short_distance_report()
        print(json.dumps(result,indent=2,sort_keys=True))
        return
    if not args.spectral:result['spacetime']=spacetime_report()
    if not args.continuum:result['spectral']=spectral_report()
    print(json.dumps(result,indent=2,sort_keys=True))

# K coupling reference sources, embedded verbatim as strings for standalone replay.
# Derived from research/yang-mills/261210-sail-flow/coupling. No network fetch.
PREPARATION = {
'capture.cpp': '#include <limits>\n#include <cstdlib>\nstatic_assert(std::numeric_limits<double>::is_iec559 && std::numeric_limits<double>::digits==53,"binary64 required");\n#include <array>\n#include <vector>\n#include <random>\n#include <cmath>\n#include <cstdio>\nusing namespace std;\nusing Q=array<double,4>;\nQ conjq(Q q){return {q[0],-q[1],-q[2],-q[3]};}\nQ mul(Q a,Q b){return {a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]};}\ndouble dot(Q a,Q b){double v=0;for(int j=0;j<4;j++)v+=a[j]*b[j];return v;}\nlong checks=0, frameFailures=0;\ndouble maxError=0;\nstruct Sim{\nmt19937_64 rng;\nstatic double uni(mt19937_64& g){\n    const double x = ldexp(static_cast<double>(g()),-64);\n    return x < 1 ? x : nextafter(1.,0.);\n}\nbool pending=false;\ndouble spare=0;\ndouble norm(mt19937_64& g){\n    if(pending){pending=false; return spare;}\n    double u,v,r;\n    do {\n        u=2*uni(g)-1;\n        v=2*uni(g)-1;\n        r=u*u+v*v;\n    } while(r>1 || r==0);\n    const double scale=sqrt(-2*log(r)/r);\n    spare=v*scale;\n    pending=true;\n    return u*scale;\n}\nint L,T=4;vector<Q> q;vector<vector<array<int,3>>> staples;vector<array<int,4>> probe;double c[9];\nQ haar(){Q x;for(auto &z:x)z=norm(rng);double r=sqrt(dot(x,x));for(auto &z:x)z/=r;return x;}\nSim(int n,int seed):rng(seed){\nint m=n+1,D[3]={m*m,m,1};vector<int> ids(3*m*m*m);L=0;\nfor(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int z=0;z<m;z++){int p=x*m*m+y*m+z,v[]={x,y,z};for(int a=0;a<3;a++)if(v[a]<n)ids[3*p+a]=++L;}\nstaples.resize(L+1);\nfor(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int z=0;z<m;z++){int p=x*m*m+y*m+z,v[]={x,y,z};for(int a=0;a<3;a++)for(int b=a+1;b<3;b++)if(v[a]<n&&v[b]<n){\narray<int,4> f={ids[3*p+a],ids[3*(p+D[a])+b],-ids[3*(p+D[b])+a],-ids[3*p+b]};\nif(a==0&&b==1&&z==n/2&&x>=n/2-1&&x<=n/2&&y>=n/2-1&&y<=n/2)probe.push_back(f);\nfor(int j=0;j<4;j++){int e=f[j];array<int,3> t={f[(j+1)%4],f[(j+2)%4],f[(j+3)%4]};if(e>0)t={-t[2],-t[1],-t[0]};staples[abs(e)].push_back(t);}\n}}\nif(probe.size()!=4)abort();\nq.resize((L+1)*T);for(auto &z:q)z=haar();\nfor(int j=0;j<=8;j++)c[j]=(j+1)*exp(-(.25*2/.1415425963089797)*j*(j+2)/4);\n}\nQ get(int t,int e){Q z=q[t*(L+1)+abs(e)];return e<0?conjq(z):z;}\ndouble kernel(double x){double a=1,b=2*x,s=1+c[1]*b;for(int i=2;i<=8;i++){double h=2*x*b-a;s+=c[i]*h;a=b;b=h;}return s;}\nvoid sweep(){for(int t=0;t<T;t++)for(int e=1;e<=L;e++){Q sum={},x=get(t,e),y=haar();for(auto f:staples[e]){Q h=mul(mul(get(t,f[0]),get(t,f[1])),get(t,f[2]));for(int j=0;j<4;j++)sum[j]+=h[j];}\ndouble ratio=exp((dot(y,sum)-dot(x,sum))*.25*16*.1415425963089797*(t==0||t==T-1?.5:1));\nfor(int k:{t-1,t+1})if(k>=0&&k<T){Q h=get(k,e);ratio*=kernel(dot(h,y))/kernel(dot(h,x));}\nif(uni(rng)<ratio)q[t*(L+1)+e]=y;\n}}\n// The pilot enumerates the four XY plaquettes in x-major, then y order.\n// Begin each oriented loop at the central vertex and glue SW, SE, NE, NW.\nvoid emit(int t) {\n    constexpr int faceOrder[] = {0, 2, 3, 1};\n    constexpr int centralCorner[] = {2, 3, 0, 1};\n    array<Q, 4> face;\n    double direct = 0;\n    for (int i = 0; i < 4; ++i) {\n        const auto& edges = probe[faceOrder[i]];\n        Q product{1, 0, 0, 0};\n        for (int k = 0; k < 4; ++k)\n            product = mul(product, get(t, edges[(centralCorner[i]+k)%4]));\n        face[i] = product;\n        direct += mul(mul(get(t,edges[0]),get(t,edges[1])),\n                      mul(get(t,edges[2]),get(t,edges[3])))[0];\n    }\n    // Value: the four oriented faces. Perception: two views at one vertex.\n    const array<Q,3> left{mul(face[0],face[1]),face[2],face[3]};\n    const array<Q,3> right{face[0],mul(face[1],face[2]),face[3]};\n    // Action: decode the grouped face in the shared frame.\n    const Q recovered = mul(conjq(right[0]),left[0]);\n    const double folded = (right[0][0]+recovered[0]+left[1][0]+left[2][0])/4;\n    const double error = fabs(folded-direct/4);\n    if (!(error < 1e-12)) abort();\n    if (error > maxError) maxError = error;\n    ++checks;\n    // Rotate the right witness alone by the unit quaternion i.\n    const Q rotated = mul(mul(Q{0,1,0,0},right[0]),Q{0,-1,0,0});\n    if (fabs(mul(conjq(rotated),left[0])[0]-recovered[0]) > 1e-10)\n        ++frameFailures;\n    printf("%.17g", direct/4);\n    for (const Q& value : {left[0],left[1],left[2],right[0]})\n        for (double coordinate : value) printf(",%.17g", coordinate);\n#ifdef EXPORT_ZIPPER_RECEIPT\n    for (const Q& value : {recovered, face[1]})\n        for (double coordinate : value) printf(",%.17g", coordinate);\n#endif\n}\n};\n#ifndef MATCHED_PREPARATION\nint main(){\n    Sim a(4,10105), b(4,20106);\n    for(int sweep=0;sweep<120;sweep++){\n        a.sweep(); b.sweep();\n        if(sweep<40) continue;\n        for(Sim* replica : {&a,&b})\n            for(int tick : {1,2}){\n                replica->emit(tick);\n                puts("");\n            }\n    }\n    fprintf(stderr,"%ld comparisons, max error %.3g, frame swaps detected %ld\\n",checks,maxError,frameFailures);\n}\n\n#endif\n',
'q1_coupling.cpp': '#define MATCHED_PREPARATION\n#include "capture.cpp"\n#include <iostream>\n#include <iomanip>\n\n// Same central vertex and three oriented faces as Sim::emit.\ndouble ordered_loop(Sim& s) {\n    const int faces[] = {0,2,3}, corners[] = {2,3,0};\n    Q word{1,0,0,0};\n    for(int i=0;i<3;++i)\n        for(int j=0;j<4;++j)\n            word=mul(word,s.get(1,s.probe[faces[i]][(corners[i]+j)%4]));\n    return word[0];\n}\n\nvoid change_frame(Sim& s) {\n    Sim basis(4,50931);\n    std::vector<Q> g(125);\n    for(auto& q:g) q=basis.haar();\n    int edge=0;\n    const int stride[]={25,5,1};\n    for(int x=0;x<5;++x) for(int y=0;y<5;++y) for(int z=0;z<5;++z){\n        const int v=25*x+5*y+z, coord[]={x,y,z};\n        for(int axis=0;axis<3;++axis) if(coord[axis]<4){\n            auto& u=s.q[(s.L+1)+ ++edge];\n            u=mul(mul(g[v],u),conjq(g[v+stride[axis]]));\n        }\n    }\n}\n\nint main(){\n    Sim test(4,10105);\n    test.rng.seed(10105);\n    test.pending=false;\n    for(double expected : {-0.34211272131963855,0.87090064279605239,-1.1866317033054439,\n                           0.2209860329631694,0.34627993328691126,0.98484805816436005})\n        if(!(std::abs(test.norm(test.rng)-expected)<=1e-14))return 3;\n    int presence;\n    if(!(std::cin>>presence) || (presence!=0 && presence!=1))return 2;\n    Sim base(4,10105);\n    for(int i=0;i<=40;++i)base.sweep();\n    std::cout<<std::setprecision(17);\n    for(int frame=0;frame<2;++frame){\n        Sim field=base;\n        if(frame)change_frame(field);\n        if(presence)for(auto& c:field.q[field.L+1+100])c=-c;\n        std::cout<<ordered_loop(field)<<"\\n";\n    }\n}\n',
'q1_coupling.py': '"""Score one native paired return under the declared finite center coupling."""\nimport argparse\nimport json\nfrom pathlib import Path\nimport subprocess\nimport tempfile\n\nfrom run import verify_core\n\nHERE = Path(__file__).resolve().parent\n# Frozen from the archived boresight before executing the coupled comparison.\nEXPECTED = {0: -0.031942186142915, 1: 0.031942186142915}\nTOLERANCE = 1e-12\n\n\ndef score(packet, binary):\n    if packet.get(\'schema\') != \'ym6b-core-v1\' or \'preparation\' in packet:\n        raise ValueError(\'native paired receipt required; operator override rejected\')\n    for role in (\'selection\',\'receiver\',\'core\',\'empty\'):\n        if not isinstance(packet.get(role), dict):\n            raise ValueError(\'missing \'+role+\' receipt\')\n    ack = verify_core(packet)\n    readings = {}\n    for arm in (\'empty\', \'receiver\'):\n        receipt = packet[arm]\n        presence = receipt[\'presence\']\n        if type(presence) is not int or presence not in (0, 1):\n            raise ValueError(\'invalid presence\')\n        raw = subprocess.check_output([binary], input=str(presence), text=True)\n        original, rotated = map(float, raw.splitlines())\n        target = EXPECTED[presence]\n        readings[arm] = dict(event=receipt[\'event\'], expected=target, measured=original,\n                             gauge_rotated=rotated,\n                             passed=max(abs(original-target), abs(rotated-target),\n                                        abs(original-rotated)) <= TOLERANCE)\n    return dict(criterion=\'finite declared center coupling at 40/A/1\', core=ack,\n                verdict=\'PASS\' if all(r[\'passed\'] for r in readings.values()) else \'FAIL\',\n                readings=readings)\n\n\nif __name__ == \'__main__\':\n    parser = argparse.ArgumentParser(description=__doc__)\n    parser.add_argument(\'packet\', type=Path)\n    args = parser.parse_args()\n    with tempfile.TemporaryDirectory() as d:\n        binary = Path(d)/\'coupling\'\n        subprocess.run([\'c++\',\'-std=c++17\',\'-O2\',\'-ffp-contract=off\',str(HERE/\'q1_coupling.cpp\'),\'-o\',str(binary)],check=True)\n        print(json.dumps(score(json.loads(args.packet.read_text()),binary),indent=2))\n',
'run.py': '"""Run the matched ZX preparation control, or score a supplied JSON packet."""\nfrom fractions import Fraction\nfrom math import dist\nimport argparse\nimport json\nimport pathlib\nimport shutil\nimport subprocess\nimport tempfile\n\nHERE = pathlib.Path(__file__).resolve().parent\n\n\ndef verify_core(packet):\n    """Replay a declared native electron return and validate its empty companion."""\n    selected, received = packet[\'selection\'], packet[\'receiver\']\n    core, empty = packet.get(\'core\'), packet.get(\'empty\')\n    if not isinstance(core, dict) or not isinstance(empty, dict):\n        raise ValueError(\'missing native core or empty receipt\')\n    end = received.get(\'consumed\')\n    start = received.get(\'parent\')\n    if not all(isinstance(v, str) and v for v in (start, end)) or start == end:\n        raise ValueError(\'invalid native endpoints\')\n    if (received.get(\'event\') != \'ZX/\'+end or selected.get(\'event\') != received[\'event\']\n            or selected.get(\'selected\') != end or selected.get(\'site\') != \'ZX\'\n            or received.get(\'site\') != \'ZX\' or received.get(\'presence\') != 1\n            or core.get(\'carrier\') != \'electron\' or core.get(\'source\') != start\n            or core.get(\'reverse\') != [end, start] or core.get(\'forward\') != [start, end]):\n        raise ValueError(\'native event or orientation mismatch\')\n    path = core.get(\'path\')\n    if not isinstance(path, list) or not path or not isinstance(path[0], str):\n        raise ValueError(\'missing native path\')\n    initial = int(path[0])\n    if initial <= 0 or initial % 2 != 1 or received.get(\'before\') != str(initial):\n        raise ValueError(\'invalid native start\')\n    value = 3*initial+1\n    expected = [str(initial), str(value)]\n    while value % 2 == 0:\n        value //= 2\n        expected.append(str(value))\n    if path != expected or received.get(\'after\') != str(value):\n        raise ValueError(\'fold replay mismatch\')\n    eid = empty.get(\'consumed\')\n    ep = empty.get(\'parent\')\n    if (not all(isinstance(v, str) and v for v in (eid, ep))\n            or len({eid, ep, start, end}) != 4 or empty.get(\'event\') != \'ZX/\'+eid\n            or empty.get(\'presence\') != 0 or empty.get(\'site\') != \'ZX\'\n            or empty.get(\'path\') != [] or empty.get(\'forward\') != [ep,eid]\n            or empty.get(\'reverse\') != [eid,ep]):\n        raise ValueError(\'unconfirmed empty companion\')\n    return {\'status\':\'VERIFIED\', \'event\':received[\'event\'], \'path\':expected,\n            \'empty_event\':empty[\'event\'],\n            \'native_zipper\':{\'zx_origin\':received[\'event\'], \'ordinal_offsets\':list(range(1-len(path),1)),\n                             \'step_ratios\':[str(Fraction(int(b),int(a))) for a,b in zip(path,path[1:])],\n                             \'joined_ratio\':str(Fraction(value,initial)),\n                             \'empty_origin\':empty[\'event\']}}\n\n\ndef apply(packet, binary, require_core=False):\n    ack = verify_core(packet) if require_core or any(k in packet for k in ("schema","core","empty")) else None\n    if "schema" in packet and packet["schema"] != "ym6b-core-v1":\n        raise ValueError("unknown core schema")\n    selected, received = packet[\'selection\'], packet[\'receiver\']\n    prep = packet.get(\'preparation\')\n    if prep is None:\n        return {\'status\':\'UNRESOLVED\', \'reason\':\'missing gauge preparation\', **({\'core_ack\':ack} if ack else {})}\n    if any(not received.get(k) or received[k] != selected.get(k) or received[k] != prep.get(k)\n           for k in (\'event\',\'site\')) or received[\'site\'] != \'ZX\':\n        raise ValueError(\'event or site mismatch\')\n    if (not selected.get(\'selected\') or selected[\'selected\'] != received.get(\'consumed\')\n        or prep.get(\'passage\') != received[\'consumed\'] or received.get(\'presence\') != 1):\n        raise ValueError(\'consumed passage mismatch\')\n    if not prep.get(\'rule_source\') or len(prep[\'factor\']) != 4:\n        raise ValueError(\'expected a sourced SU(2) preparation in the pilot frame\')\n    fields = [prep[k] for k in (\'seed\',\'sweep\',\'tick\',\'link\')] + prep[\'factor\']\n    data = subprocess.run([binary],input=\' \'.join(map(str,fields)),text=True,\n                          check=True,capture_output=True).stdout.splitlines()\n    # emit() returns the pilot\'s four-face Wilson average first, followed by its grouped faces.\n    means = [float(line.split(\',\')[0]) for line in data]\n    def ordered(line):\n        row=list(map(float,line.split(\',\')))\n        yz,x=row[1:5],row[5:9]\n        return yz[0]*x[0]-sum(a*b for a,b in zip(yz[1:],x[1:]))\n    ordered_reads=[ordered(line) for line in data]\n    labels=(\'empty_before\',\'occupied_before\',\'empty_after\',\'occupied_after\')\n    zipper={}\n    if ack:\n        for label,line in zip(labels,data):\n            row=list(map(float,line.split(\',\')))\n            if len(row)!=25: raise ValueError(\'field zipper requires extended pilot receipt\')\n            recovered,direct=row[17:21],row[21:25]\n            residual=dist(recovered,direct)\n            if not residual < 1e-12: raise ValueError(\'field middle differs from direct face\')\n            zipper[label]={\'recovered_Z\':recovered,\'direct_Z\':direct,\'residual\':residual}\n\n    return dict(event=received[\'event\'],consumed=received[\'consumed\'],rule_source=prep[\'rule_source\'],\n                empty_before=means[0],occupied_before=means[1],empty_after=means[2],occupied_after=means[3],\n                ordered_YZX=dict(zip((\'empty_before\',\'occupied_before\',\'empty_after\',\'occupied_after\'),ordered_reads)),\n                observable=\'dimensionless four-face Wilson average\',native_energy_status=\'UNRESOLVED\',\n                **({\'core_ack\':ack,\'field_zipper\':zipper,\'middle_correspondence\':\'UNVERIFIED\'} if ack else {}))\n\n\ndef demo(binary):\n    runtime = shutil.which(\'jsc\') or \'/System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc\'\n    if not pathlib.Path(runtime).is_file():\n        runtime=shutil.which(\'node\')\n        if not runtime: raise RuntimeError(\'JavaScriptCore or Node.js required for demo\')\n        command=[runtime,\'-e\',"global.print=console.log;require(\'./receipts.js\')"]\n    else: command=[runtime,\'receipts.js\']\n    lines=subprocess.check_output(command,cwd=HERE,text=True).splitlines()\n    for line in lines:\n        packet=json.loads(line)\n        assert apply(packet,binary)[\'status\']==\'UNRESOLVED\'\n        r=packet[\'receiver\']\n        packet[\'preparation\']=dict(event=r[\'event\'],site=\'ZX\',passage=r[\'consumed\'],seed=10105,\n                                   sweep=40,tick=1,link=100,factor=[1,0,0,0],rule_source=\'identity control\')\n        identity=apply(packet,binary)\n        assert identity[\'empty_after\']==identity[\'occupied_after\'] and identity[\'empty_before\']==identity[\'occupied_before\']\n        packet[\'preparation\'].update(factor=[-1,0,0,0],rule_source=\'constructed center flip on link 100\')\n        changed=apply(packet,binary)\n        assert changed[\'empty_before\']!=changed[\'occupied_before\']\n        print(json.dumps(changed))\n        packet[\'preparation\'][\'passage\']=\'substituted\'\n        try: apply(packet,binary)\n        except ValueError: pass\n        else: raise AssertionError(\'substituted passage accepted\')\n\n\nif __name__==\'__main__\':\n    parser=argparse.ArgumentParser(description=__doc__)\n    parser.add_argument(\'--input\',type=pathlib.Path)\n    parser.add_argument(\'--require-core\',action=\'store_true\',help=\'require native occupied and confirmed-empty receipts\')\n    args=parser.parse_args()\n    if args.require_core and not args.input: parser.error(\'--require-core needs --input\')\n    with tempfile.TemporaryDirectory() as directory:\n        binary=pathlib.Path(directory)/\'paired\'\n        subprocess.run([\'c++\',\'-std=c++17\',\'-O2\',\'-ffp-contract=off\',str(HERE/\'paired.cpp\'),\'-o\',binary],check=True)\n        if args.input: print(json.dumps(apply(json.loads(args.input.read_text()),binary,args.require_core),indent=2))\n        else: demo(binary)\n',
'check_q1_coupling.py': '"""Replay the valid paired passage and the contract\'s adverse controls."""\nimport copy\nimport json\nimport subprocess\nimport tempfile\nfrom pathlib import Path\nfrom q1_coupling import HERE, score\n\ndef replay(packet):\n    with tempfile.TemporaryDirectory() as d:\n        binary = Path(d)/\'coupling\'\n        subprocess.run([\'c++\',\'-std=c++17\',\'-O2\',\'-ffp-contract=off\',str(HERE/\'q1_coupling.cpp\'),\'-o\',str(binary)],check=True)\n        result = score(packet,binary)\n        if result[\'verdict\']!=\'PASS\': raise ValueError(\'T1 reading outside calibration\')\n        controls={}\n        for kind in (\'equal-valued replacement\',\'missing receiver\',\'missing empty\',\'changed fold\',\'override\'):\n            q=copy.deepcopy(packet)\n            if kind==\'equal-valued replacement\': q[\'receiver\'][\'consumed\']=\'alternate-at-1\'\n            elif kind==\'missing receiver\': del q[\'receiver\']\n            elif kind==\'missing empty\': del q[\'empty\']\n            elif kind==\'changed fold\': q[\'core\'][\'path\'][2]=\'3\'\n            else: q[\'preparation\']={}\n            try: score(q,binary)\n            except ValueError as err: controls[kind]=str(err)\n            else: raise AssertionError(kind)\n        return dict(valid=result, rejected=controls)\n\nif __name__==\'__main__\':\n    import sys\n    print(json.dumps(replay(json.loads(Path(sys.argv[1]).read_text())),indent=2))\n',
'native.json': '{\n  "schema": "ym6b-core-v1",\n  "selection": {\n    "site": "ZX",\n    "event": "ZX/occupied-1",\n    "selected": "occupied-1"\n  },\n  "receiver": {\n    "site": "ZX",\n    "event": "ZX/occupied-1",\n    "consumed": "occupied-1",\n    "presence": 1,\n    "parent": "start-o",\n    "before": "1",\n    "after": "1"\n  },\n  "core": {\n    "carrier": "electron",\n    "source": "start-o",\n    "forward": [\n      "start-o",\n      "occupied-1"\n    ],\n    "reverse": [\n      "occupied-1",\n      "start-o"\n    ],\n    "path": [\n      "1",\n      "4",\n      "2",\n      "1"\n    ]\n  },\n  "empty": {\n    "site": "ZX",\n    "event": "ZX/empty-1",\n    "consumed": "empty-1",\n    "parent": "start-e",\n    "presence": 0,\n    "forward": [\n      "start-e",\n      "empty-1"\n    ],\n    "reverse": [\n      "empty-1",\n      "start-e"\n    ],\n    "path": []\n  }\n}',
}

if __name__=='__main__':
    main()
