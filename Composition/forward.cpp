// One column of the four-port star. No threshold, routing decision or input from a winner.
#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <vector>
using Complex = std::complex<double>;
using State = std::array<Complex,5>;
struct Sweep { double center, link; };

static inline State slope(const State& u, const double* diag, Sweep z) {
    State out;
    Complex sum=0.;
    for(int i=1;i<=4;++i) {
        sum+=u[i];
        auto y=diag[i-1]*u[i]+z.link*u[0];
        out[i]={y.imag(),-y.real()};
    }
    auto c=z.center*u[0]+z.link*sum;
    out[0]={c.imag(),-c.real()};
    return out;
}
static inline State shift(const State& u, const State& v, double step) {
    State y;
    for(int i=0;i<5;++i) y[i]=u[i]+step*v[i];
    return y;
}
static void integrate(int n, int steps, double T, const double* shares,
                      const double* gains, double* output, const std::vector<Sweep>& sweep) {
    double dt=T/steps;
    #pragma omp parallel for schedule(static)
    for(int j=0;j<n;++j) {
        State u={1.,0.,0.,0.,0.};
        double d[4];
        for(int i=0;i<4;++i) {
            double x=shares[4*j+i];
            d[i]=x/(x+gains[i])-.5;
        }
        for(int k=0;k<steps;++k) {
            auto a=slope(u,d,sweep[2*k]);
            auto b=slope(shift(u,a,.5*dt),d,sweep[2*k+1]);
            auto c=slope(shift(u,b,.5*dt),d,sweep[2*k+1]);
            auto e=slope(shift(u,c,dt),d,sweep[2*k+2]);
            for(int i=0;i<5;++i)
                u[i]+=dt/6.*(a[i]+2.*(b[i]+c[i])+e[i]);
        }
        for(int i=0;i<5;++i) output[5*j+i]=std::norm(u[i]);
    }
}

extern "C" void propagate(int n, int steps, double T, const double* shares,
                          const double* gains, double* output) {
    // Subtract 0.5 I throughout. Global phase cannot affect the output powers.
    std::vector<Sweep> sweep(2*steps+1);
    for(int i=0;i<=2*steps;++i) {
        double s=double(i)/(2*steps), a=std::sin(std::acos(-1.)*s);
        sweep[i]={-.7+1.4*s*s*(3.-2.*s),.2*a*a};
    }
    integrate(n,steps,T,shares,gains,output,sweep);
}

extern "C" void checked(int n, int steps, double T, const double* shares,
                        const double* gains, double* output, const double* samples) {
    std::vector<Sweep> sweep(2*steps+1);
    for(int k=0;k<=2*steps;++k)
        sweep[k]={samples[2*k],samples[2*k+1]};
    integrate(n,steps,T,shares,gains,output,sweep);
}
