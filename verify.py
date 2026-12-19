"""Standalone numerical checks. The uniform bounds are proved analytically."""
from fractions import Fraction as F
from math import cos,sin,exp,sinh,cosh,sqrt,pi,fsum,prod

speeds=[F(1,4),F(1,2),F(1),F(2),F(4)]
atoms=[F(4)**i for i in range(-3,4)]
weights=[prod(1+s*s*x*x for s in speeds)/prod(x*x-y*y for y in atoms if y!=x) for x in atoms]
assert sum(weights)==0
mass=sum(w for w in weights if w>0)
measures=[[max(0,sgn*w)/mass for w in weights] for sgn in (1,-1)]
assert all(sum(p)==1 for p in measures)
for s in speeds:
    data=[sum(w/(1+x*x*s*s) for x,w in zip(atoms,p)) for p in measures]
    assert data[0]==data[1]
    print("ratio",s,"both normal fractions",data[0])
D=[sum(w*x/(1+x*x) for x,w in zip(atoms,p)) for p in measures]
print("drag fractions",D,"absolute difference",float(abs(D[0]-D[1])))
assert F('0.04918') < D[0] < F('0.04919')
assert F('0.07314') < D[1] < F('0.07315')
assert D[1]-D[0] > F('0.02395')

# Independently integrate the modal equation by its exact exponential step
# for a piecewise-constant traveling drive. Test mode phase and power.
def steady(x,n):
    dt=2*pi/n
    decay=exp(-dt/x)
    transfer=(1-decay)/(1-decay*complex(cos(dt),-sin(dt)))
    lag=complex(cos(dt/2),-sin(dt/2))
    q=transfer*lag
    # q is response at the end of a step with midpoint forcing.
    return q
for x in map(float,atoms):
    z=steady(x,65536)
    q=1/(1+1j*x)
    assert abs(z-q)<1e-7
    assert abs(-z.imag-x*abs(z)**2)<2e-7
print("PASS one-period modal response and power balance")

def normal(u):
    # u = log(x s)
    z=exp(-2*abs(u))
    return (z if u>0 else 1)/(1+z)
for m in (1,4,9,16,25,36,49):
    h=pi/sqrt(m)
    q=exp(-pi*pi/h)
    T=(m+.5)*h
    bound=2*q/(1-q)+2*h/pi*exp(-T)/((1-exp(-h))*(1-exp(-2*T)))
    nodes=[h*(i+.5) for i in range(m)]
    w=[h/pi/sinh(t) for t in nodes]
    errors=[]
    for j in range(-1024,1025):
        u=j/32
        terms=[]
        exact=.5/cosh(u)
        for t,b in zip(nodes,w):
            lhs=normal(u-t)-normal(u+t)
            rhs=sinh(t)*exact*(1/cosh(u+t)+1/cosh(u-t))
            assert abs(lhs-rhs)<2e-14
            terms.append(b*lhs)
        errors.append(abs(fsum(terms)-exact))
    gain=2*fsum(w)
    assert max(errors)<bound+1e-14
    assert gain<=2/pi*fsum(1/(j+.5) for j in range(m))+1e-14
    print("n",2*m,"largest sampled error",max(errors),"upper bound",bound,"noise gain",gain)
print("PASS")
