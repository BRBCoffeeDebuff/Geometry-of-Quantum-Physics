// Direct Taylor integration in physical time of (h - I/2), no splitting.
// Inputs are branch detunings, common pulse duration, taper and link angle.
#include <cmath>
#include <complex>
#include <vector>
using C=std::complex<double>;
constexpr int L=18;
struct Pulse {double a[4],b[L];};
extern "C" void star(int n,const double* d,double T,double step,int power,
                     double angle,double* out){
    const int m=std::ceil(T/step);
    const double pi=std::acos(-1.), h=T/m, ds=1./m, r=std::cos(angle), f=std::sin(angle);
    std::vector<Pulse> pulse(m);
    for(int j=0;j<m;++j){
        Pulse &z=pulse[j];
        const double s=j*ds, w=power*pi, t=w*s;
        z.a[0]=-.7+1.4*s*s*(3-2*s);
        z.a[1]=8.4*s*(1-s)*ds;
        z.a[2]=4.2*(1-2*s)*ds*ds;
        z.a[3]=-2.8*ds*ds*ds;
        z.b[0]=power==2?-.2*std::cos(t):.4*std::sin(t);
        z.b[1]=(power==2?.2*std::sin(t):.4*std::cos(t))*w*ds;
        for(int k=2;k<L;++k) z.b[k]=-z.b[k-2]*(w*ds)*(w*ds)/(k*(k-1));
        if(power==2) z.b[0]+=.2;
    }
    #pragma omp parallel for schedule(static) if(n>60)
    for(int i=0;i<n;++i){
        const double u=d[2*i]-.5,v=d[2*i+1]-.5;
        C a[L+1]={1.},b[L+1]={},c[L+1]={},bright[L];
        for(const Pulse &z:pulse){
            for(int k=0;k<L;++k){
                bright[k]=r*b[k]+f*c[k];
                C line=0.,hub=0.;
                for(int l=0;l<=k;++l){
                    hub+=z.b[l]*bright[k-l];
                    line+=z.b[l]*a[k-l];
                }
                for(int l=0;l<=k && l<4;++l) hub+=z.a[l]*a[k-l];
                const C factor(0,-h/(k+1));
                a[k+1]=factor*hub;
                b[k+1]=factor*(u*b[k]+r*line);
                c[k+1]=factor*(v*c[k]+f*line);
            }
            for(int k=L;k>0;--k){
                a[k-1]+=a[k]; b[k-1]+=b[k]; c[k-1]+=c[k];
            }
        }
        out[3*i]=std::norm(a[0]); out[3*i+1]=std::norm(b[0]); out[3*i+2]=std::norm(c[0]);
    }
}
