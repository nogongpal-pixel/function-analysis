"""Make the six vector graphs. Run in the paper subdirectory."""
import csv, math
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as color
from pathlib import Path
Path('fig').mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('Body','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('Title','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
navy='#153449'; light='#DBE6EA'; teal='#037A73'; rust='#AF451F'; gray='#516977'; mint='#E4F5F0'
def start(file,h=188):
    global c,H
    H=h
    c=Canvas('fig/'+file+'.pdf',pagesize=(500,h),invariant=1)
    c.setTitle('F(z)    /    '+file)
    c.setLineCap(1);c.setLineJoin(1)
def finish():
    c.showPage();c.save()
def line(x,y,X,Y,cl=light,w=.6,d=None):
    c.setStrokeColor(color(cl));c.setLineWidth(w);c.setDash(d or []);c.line(x,y,X,Y);c.setDash([])
def text(x,y,t,cl=gray,size=9,anchor='left',bold=False):
    c.setFillColor(color(cl));c.setFont('Title' if bold else 'Body',size)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[anchor](x,y,t)
def mark(x,y,r=3,cl=rust):
    c.setStrokeColor(color('#ffffff'));c.setFillColor(color(cl));c.setLineWidth(1)
    c.circle(x,y,r,fill=1,stroke=1)
def curve(arr,cl=teal,width=1.8,join=True):
    if join:
        v=c.beginPath();v.moveTo(*arr[0])
        for x,y in arr[1:]:v.lineTo(x,y)
        c.setStrokeColor(color(cl));c.setLineWidth(width);c.drawPath(v)
def frame(x1,x2,y1,y2,xt,yt,xname,yname,left=37,right=480):
    W=right-left; b=23; T=H-23
    X=lambda x:left+(x-x1)*W/(x2-x1)
    Y=lambda y:b+(y-y1)*(T-b)/(y2-y1)
    fmt=lambda t:f'{t:g}'.replace('-','−')
    text(left,H-10,yname,navy,9,'left',True)
    for y in yt:
        line(left,Y(y),right,Y(y),gray if y==0 else light,.75 if y==0 else .6)
        text(left-6,Y(y)-2.9,fmt(y),gray,8.3,'right')
    for x in xt:
        line(X(x),b,X(x),T,gray if x==0 else light,.7 if x==0 else .45)
        text(X(x),b-14,fmt(x),gray,8.3,'center')
    text(right+14,b-14,xname,navy,9,'right' if right>481 else 'center',True)
    return X,Y
roots=list(csv.DictReader(open('../roots/zeros.csv')))
real=list(csv.DictReader(open('../extrema/real.csv')))
a=[(float(row['re_center']),float(row['im_center'])) for row in roots]
b=[float(row['root_center']) for row in real]
from scipy.special import roots_legendre
import numpy as np
# Only graphics use floating quadrature. x=exp(-u).
u,q=roots_legendre(200)
u=(u+1)*24; q=q*24*np.exp(-u); v=u*np.exp(-u)
def F(z):return z*float(np.dot(q,np.exp(z*v)))
start('real',203)
X,Y=frame(-24,2.1,-2,3.2,[-24,-20,-16,-12,-8,-4,0,2],[-2,-1,0,1,2,3],'x','F(x)',29,475)
line(X(-24),Y(-1),X(2),Y(-1),rust,.9,[3,4])
curve([(X(x),Y(F(x))) for x in np.linspace(-24,1.9,700)])
for x,y in [(b[0],F(b[0])),(b[1],F(b[1])),(0,0),(1,F(1))]:
    mark(X(x),Y(y),3.5,navy if x in [0,1] else rust)
text(X(-23.7),Y(-1)+5,'y = −1',rust,9)
text(X(-.5),Y(1.291)-3,'(1, 1.29129)',navy,9,'right',True)
text(X(-.7),Y(0)+6,'(0, 0)',navy,8.5,'right')
line(X(b[0]),Y(-1.52),X(-5.35),Y(-.57),rust,.65)
text(X(-5.2),Y(-.56),'min',rust,8.5,'left',True)
line(X(b[1]),Y(-1.45),X(-10.5),Y(-.65),rust,.65)
text(X(-10.6),Y(-.62),"F″ = 0",rust,8.5,'right',True)
finish()
start('saddle',159)
X,Y=frame(0,1,0,.42,[0,.2,.4,.6,.8,1],[0,.1,.2,.3,.4],'x','−x log x',30,470)
curve([(X(x),Y(-x*math.log(x) if x else 0))for x in np.linspace(0,1,800)])
p=1/math.e
line(X(p),Y(0),X(p),Y(p),rust,.9,[2,3])
mark(X(p),Y(p),3.5)
text(X(p)+9,Y(p)+2,'(1/e, 1/e)',rust,9,'left',True)
from scipy.optimize import brentq
m1,m2=(brentq(lambda x:-x*math.log(x)-.25,*r)for r in [(1e-10,p),(p,1)])
line(X(m1),Y(.25),X(m2),Y(.25),navy,1,[2,3])
for t in [m1,m2]:mark(X(t),Y(.25),3,navy)
text(X((m1+m2)/2),Y(.25)-14,'0.25',navy,8.4,'center')
finish()
start('steps',170)
X,Y=frame(1,49,2.64,3.6,[1,5,10,20,30,40,49],[2.8,3,3.2,3.4,3.6],'m','|xₘ₊₁ − xₘ|',31,475)
line(X(1),Y(math.e),X(49),Y(math.e),rust,.9,[4,3]);text(X(40),Y(math.e)+4,'e ≈ 2.71828',rust,9)
s=[(X(j+1),Y(b[j]-b[j+1])) for j in range(49)]
curve(s,teal,1)
for x,y in s:mark(x,y,2.5,teal)
text(X(3),Y(3.463),'3.53389',navy,8.5)
finish()
start('complex',182)
X,Y=frame(0,180,-9,1.1,[0,30,60,90,120,150,180],[-8,-6,-4,-2,0],'','Re z',29,484)
for j,(x,y) in enumerate(a[:10],1):
    for v0 in [2*math.pi*math.e*(j-.5)]:line(X(v0),Y(-9),X(v0),Y(1.1),rust,.6,[2,3])
    mark(X(y),Y(x),3.8,teal)
    text(X(y),Y(x)+8,str(j),navy,8.1,'center',True)
mark(X(0),Y(0),3.8,navy)
text(X(180),H-10,'Im z  →',navy,9,'right',True)
finish()
start('delta',170)
X,Y=frame(0,100,-.0005,.052,[0,10,21,30,40,50,60,70,80,90,100],[0,.01,.02,.03,.04,.05],'k','Im zₖ − 2πe(k − 1/8)',37,475)
v=[(X(int(t['k'])),Y(float(t['height_correction']))) for t in roots[:100]]
curve(v)
for j,(x,y) in enumerate(v):
    if j%5==0 or j<10:mark(x,y,2.3,teal)
mark(*v[20],3.6,rust)
line(v[20][0],v[20][1]-6,v[20][0],Y(.03),rust,.6)
text(v[20][0],Y(.024),'0.04781890',rust,8.5,'center',True)
finish()
start('gaps',174)
X,Y=frame(17,100,-98,101,[17,21,30,42,50,60,70,80,90,100],[-80,-40,0,40,80],'k','10⁶ (dₖ − 2πe)',37,475)
v=[(X(int(t['k'])-1),Y(1e6*float(t['gap_from_previous_minus_2pi_e']))) for t in roots[17:101]]
curve(v,teal,1.6)
for j,(x,y) in enumerate(v):
    if j%4==0 or j<10:mark(x,y,2.3,teal)
for j,lab,off in [(21,'k = 21',40),(42,'k = 42',37)]:
    x,y=v[j-17];mark(x,y,3.6,rust);line(x+3,y+4,x+off-6,y+20,rust,.65);text(x+off,y+18,lab,rust,8.7,'left',True)
finish()
