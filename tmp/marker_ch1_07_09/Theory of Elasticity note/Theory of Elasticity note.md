$$\sigma_{xx} + \sigma_{yy} = \Delta \chi, \quad u_{xx} + u_{yy} = \frac{\partial u_x}{\partial x} + \frac{\partial u_y}{\partial y} \equiv \operatorname{div} \mathbf{u},$$

and, since by (7.6) div u is harmonic, we conclude that the function χ satisfies the equation

| $\triangle \triangle \chi = 0,$ | (7.11) |
|---------------------------------|--------|
|---------------------------------|--------|

i.e. it is biharmonic. This function is called the *stress function.* When the plane problem has been solved and the function χ is known, the longitudinal stress σ <sup>ζ</sup> <sup>ζ</sup> is determined at once from the formula

$$\sigma_{zz} = \sigma E(u_{xx} + u_{yy})/(1 + \sigma)(1 - 2\sigma) = \sigma(\sigma_{xx} + \sigma_{yy}),$$

$$\sigma_{zz} = \sigma \Delta \chi.$$
 (7.12)

or

## PROBLEMS

PROBLEM 1. Determine the deformation of a long rod (with length /) standing vertically in a gravitational field.

SOLUTION. We take the z-axis along the axis of the rod, and the xy-plane in the plane of its lower end. The equations of equilibrium are *daxi/dxi - doyi/dXi* = 0, *dcxi/dxi = pg.* On the sides of the rod all the components σ,-fc except σ" must vanish, and on the upper end (z = /) σχχ *= ayt =* σχχ = 0. The solution of the equations of equilibrium satisfying these conditions is *oxx = - pg{l* — z), with all other *aik* zero. From *aik* we find *uik* to be *uxx = uyy = apg{l-z)/E,uxx - - pg(l - z)/E,uxy = uxs - uyx -* 0, and hence by integration we have the components of the displacement vector, *ux = apg{l - z)x/E, uy - apg{l - z)y/Et ux - - (pg/2E){l2 -{l-* ζ*) 2 -* σ*{*χ*<sup>2</sup> + y<sup>2</sup> )}.*  The expression for *ux* satisfies the boundary condition *ux* = 0 only at one point on the lower end of the rod. Hence the solution obtained is not valid near the lower end.

PROBLEM 2. Determine the deformation of a hollow sphere (with external and internal radii *R2* and *Rv)* with a pressure *px* inside and *p2* outside.

SOLUTION. We use spherical polar coordinates, with the origin at the centre of the sphere. The displacement vector u is everywhere radial, and is a function of r alone. Hence curl u = 0, and equation (7.5) becomes grad div u = 0. Hence

$$\text{div } \mathbf{u} = \frac{1}{r^2} \frac{d(r^2 u)}{dr} = \text{constant} \equiv 3a,$$

or u = *ar + b/r2 .* The components of the strain tensor are (see formulae (1.7)) *urr = a-2b/r3 ,* u M = = *a* + *b/r3 .* The radial stress is

$$\sigma_{,r} = \frac{E}{(1+\sigma)(1-2\sigma)} \{(1-\sigma)u_{,r} + 2\sigma u_{0,0}\} = \frac{E}{1-2\sigma} a - \frac{2E}{1+\sigma} \frac{b}{r^3}.$$

The constants *a* and *b* are determined from the boundary conditions: σ*"* = *—px* at *r = Rit* and σ*"* = — p 2 at r = *R2.* Hence we find

$$a = \frac{p_1 R_1^3 - p_2 R_2^3}{R_2^3 - R_1^3} \cdot \frac{1 - 2\sigma}{E}, \quad b = \frac{R_1^3 R_2^3 (p_1 - p_2)}{R_2^3 - R_1^3} \cdot \frac{1 + \sigma}{2E}.$$

For example, the stress distribution in a spherical shell with a pressure *Pi -* ρ inside and p 2 = 0 outside is given by

$$\sigma_{,r} = \frac{p R_1^3}{R_2^3 - R_1^3} \left( 1 - \frac{R_2^3}{r^3} \right), \quad \sigma_{00} = \sigma_{\bullet\bullet} = \frac{p R_1^3}{R_2^3 - R_1^3} \left( 1 + \frac{R_2^3}{2r^3} \right).$$

For a thin spherical shell with thickness *h = R2 — Rt < R* we have approximately

$$u = p R^2 (1 - \sigma) / 2 E h, \quad \sigma_{\theta\theta} = \sigma_{\mu\nu} = \frac{1}{2} p R h, \quad \sigma_{rr} = \frac{1}{2} p,$$

But

$$\frac{E(1-\sigma)}{(1+\sigma)(1-2\sigma)} \frac{d}{dr} \left( \frac{1}{r^2} \frac{d(r^2u)}{dr} \right) = \rho g \frac{r}{R}.$$

ion *arr* = 0 for r = The solution finite for *r* = 0 which satisfies the condition σ*"* = 0 for r = *R* is

$$u = -\frac{g\rho R(1-2\sigma)(1+\sigma)}{10E(1-\sigma)} r \left( \frac{3-\sigma}{1+\sigma} - \frac{r^2}{R^2} \right).$$

It should be noticed that the substance is compressed (u" < 0) inside a spherical surface of radius Κ <sup>ν</sup>/{(3- σ )/3( 1 +<τ)} and stretched outside it *{µ" >* 0). The pressure at the centre of the sphere is *(3-a)gpR/\0{\-a).* 

PROBLEM 4. Determine the deformation of a cylindrical pipe (with external and internal radii *R2* and Kt), with a pressure ρ inside and no pressure outside.f

SOLUTION. We use cylindrical polar coordinates, with the z-axis along the axis of the pipe. When the pressure is uniform along the pipe, the deformation is a purely radial displacement ur « u(r). Similarly to Problem 2, we have

$$\text{div } \mathbf{u} = -\frac{1}{r} \frac{d(ru)}{dr} = \text{constant} \equiv 2a.$$

Hence *u = ar + b/r.* The non-zero components of the strain tensor are (see formulae (1.8)) *u"* = du/dr *- a — b/r2 ,*  ΐέφφ *= u/r = a + b/r2 .* From the conditions σ*" =* 0 at *r* = R2, and *arr = -* ρ at *r = Rt* , we find

$$a = \frac{pR_1^2}{R_2^2 - R_1^2} \cdot \frac{(1+\sigma)(1-2\sigma)}{E}, \quad b = \frac{pR_1^2 R_2^2}{R_2^2 - R_1^2} \cdot \frac{1+\sigma}{E}.$$

The stress distribution is given by the formulae

$$\sigma_{sr} = \frac{p R_1^2}{R_2^2 - R_1^2} \left(1 - \frac{R_2^2}{r^2}\right), \quad \sigma_{ss} = \frac{p R_1^2}{R_2^2 - R_1^2} \left(1 + \frac{R_2^2}{r^2}\right),$$

$$\sigma_{st} = 2p\sigma R_1^2/(R_2^2 - R_1^2).$$

PROBLEM 5. Determine the deformation of a cylinder rotating uniformly about its axis.

SOLUTION. Replacing the gravitational force in (7.3) by the centrifugal force *pil2 r* (where Ω is the angular velocity), we have in cylindrical polar coordinates the following equation for the displacement ur = u(r):

$$\frac{E(1-\sigma)}{(1+\sigma)(1-2\sigma)} \frac{d}{dr} \left( \frac{1}{r} \frac{d(ru)}{dr} \right) = -\rho \Omega^2 r.$$

The solution which is finite for r = 0 and satisfies the condition σ*"* = 0 for *r = R* is

$$u = \frac{\rho \Omega^2 (1+\sigma) (1-2\sigma)}{8E(1-\sigma)} r [(3-2\sigma) R^2 - r^2].$$

PROBLEM 6. Determine the deformation of a non-uniformly heated sphere with a spherically symmetrical temperature distribution.

The stress distribution in an infinite elastic medium with a spherical cavity (with radius *R)* subjected to hydrostatic compression is obtained by putting *Ri* = Λ, *R2* = oo, *p{* = 0, p 2 = *P-*

$$\sigma_{\sigma\tau} = -p\left(1 - \frac{R^3}{r^3}\right), \quad \sigma_{\sigma\sigma} = \sigma_{\leftrightarrow\leftrightarrow} = -p\left(1 + \frac{R^3}{2r^3}\right).$$

At the surface of the cavity the tangential stresses σ <sup>Μ</sup> = σφφ = - 3p/2, i.e. they exceed the pressure at infinity.

PROBLEM 3. Determine the deformation of a solid sphere (with radius *R)* in its own gravitational field.

SOLUTION. The force of gravity on unit mass in a spherical body is *-gr/R.* Substituting this expression in place of g in equation (7.3), we obtain the following equation for the radial displacement:

t In Problems 4,5 and 7 it is assumed that the length of the cylinder is maintained constant, so that there is no longitudinal deformation.

PROBLEM 8. Determine the deformation of an infinite elastic medium with a given temperature distribution Γ(χ, y, z) which is such that the temperature tends to a constant value *T0* at infinity, there being no deformation there.

SOLUTION. Equation (7.8) has an obvious solution for which corlu = 0 and

$$\text{div } \mathbf{u} = \alpha(1 + \sigma)[T(x, y, z) - T_0]/3(1 - \sigma).$$

The vector u, whose divergence is a given function defined in all space and vanishing at infinity, and whose curl is zero identically, can be written, as we know from vector analysis, in the form

$$\mathbf{u}(x, y, z) = -\frac{1}{4\pi} \operatorname{grad} \int \frac{d^3 \mathbf{v}'(\mathbf{u}'(x', y', z'))}{r} dV',$$

where

$$r = \sqrt{\{(x - x')^2 + (y - y')^2 + (z - z')^2\}}.$$

We therefore obtain the general solution of the problem in the form

$$\mathbf{u} = -\frac{\alpha(1+\sigma)}{12\pi(1-\sigma)} \operatorname{grad} \int \frac{T' - T_0}{r} dV, \quad (1)$$

where Τ *= T{x\ y\* z').

If a finite quantity of heat *q* is evolved in a very small volume at the origin, the temperature distribution can be written *T-T0* = *(q/C)6(x)o{y)o(z)y* where C is the specific heat of the medium. The integral in (1) is then *q/Cr,* and the deformation is given by

$$u = \frac{\alpha(1+\sigma)q}{12\pi(1-\sigma)C} \cdot \frac{r}{r^3}.$$

PROBLEM 9. Derive the equations of equilibrium for an isotropic body (in the absence of body forces) in terms of the components of the stress tensor.

SOLUTION . The required system of equations contains the three equations

$$\partial \sigma_{il}/\partial x_k = 0$$
 (1)

and also the equations resulting from the fact that the six different components of *uik* are not independent quantities. To derive these equations, we first write down the system of differential relations satisfied by the components of the tensor *uik.* It is easy to see that the quantities

$$u_{ik} = \frac{1}{2} \left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} \right)$$

SOLUTION. In spherical polar coordinates, equation (7.8) for a purely radial deformation is

$$\frac{d}{dr} \left( \frac{1}{r^2} \frac{d(r^2 u)}{dr} \right) = \alpha \frac{1 + \sigma}{3(1 - \sigma)} \frac{dT}{dr}.$$

The solution which is finite for *r =* 0 and satisfies the condition σ*" —* 0 for *r — R* is

$$u = \alpha \frac{1+\sigma}{3(1-\sigma)} \left\{ \frac{1}{r^2} \int_0^r T(r) r^2 dr + \frac{2(1-2\sigma)}{1+\sigma} \frac{r}{R^3} \int_0^R T(r) r^2 dr \right\}.$$

ο ο The temperature *T(r)* is measured from the value for which the sphere, if uniformly heated, is regarded as undeformed. In the above formula the temperature in question is taken as that of the outer surface of the sphere, so that *T{R)* = 0.

PROBLEM 7. The same as Problem 6, but for a non-uniformly heated cylinder with an axially symmetrical temperature distribution.

SOLUTION. We similarly have in cylindrical polar coordinates

$$u = \alpha \frac{1 + \sigma}{3(1 - \sigma)} \left\{ \frac{1}{r} \int_0^r T(r) r \, dr + (1 - 2\sigma) \frac{r}{R^2} \int_0^R T(r) r \, dr \right\}.$$

satisfy identically the relations

$$\frac{\partial^2 u_{ik}}{\partial x_i \partial x_m} + \frac{\partial^2 u_{im}}{\partial x_i \partial x_k} = \frac{\partial^2 u_{ii}}{\partial x_k \partial x_m} + \frac{\partial^2 u_{km}}{\partial x_i \partial x_i}.$$

Here there are only six essentially different relations, namely those corresponding to the following values of i, fc, /, *m:* 1122,1133,2233,1123,2213,3312. All these are retained if the above tensor equation is contracted with respect to / and m:

$$\triangle u_{ik} + \frac{\partial^2 u_{il}}{\partial x_i \partial x_k} = \frac{\partial^2 u_{il}}{\partial x_k \partial x_i} + \frac{\partial^2 u_{kl}}{\partial x_i \partial x_l}. \quad (2)$$

Substituting here *uik* in terms of *aik* according to (5.12) and using (1), we obtain the required equations:

$$(1 + \sigma) \triangle \sigma_{ik} + \frac{\partial^2 \sigma_{il}}{\partial x_i \partial x_k} = 0. \quad (3)$$

These equations remain valid in the presence of external forces constant throughout the body.

Contracting equation (3) with respect to the suffixes *i* and *k,* we find that Δ *<\*u —* 0, i.e. σΗ is a harmonic function. Taking the Laplacian of equation (3), we then find that ΔΔο- ,·\* = 0, i.e. the components aik are biharmonic functions. These results follow also from (7.6) and (7.7), since aik and uik are linearly related.

PROBLEM 10. Express the general integral of the equations of equilibrium (in the absence of body forces) in terms of an arbitrary biharmonic vector. (B. G. Galerkin 1930).

SOLUTION. It is natural to seek a solution of equation (7.4) in the form

**u = 
$$\triangle f + A \text{ grad div } f$$
.**

Hence divu = (1 + *A)d'\\* Δ ί· Substituting in (7.4), we obtain

(1 - 2<r) Δ Δ f + [2( 1 - *a)A* + 1 ] grad div Δ f = 0.

From this we see that, if f is an arbitrary biharmonic vector ( Δ Δ ί = 0), then

$$\mathbf{u} = \Delta \mathbf{f} - \frac{1}{2(1-\sigma)} \text{grad div } \mathbf{f}.$$

PROBLEM 11. Express the stresses σ", σφφ, ατφ for a plane deformation (in polar coordinates r, φ) as derivatives of the stress function.

SOLUTION. Since the required expressions cannot depend on the choice of the initial line of φ, they do not contain φ explicitly. Hence we can proceed as follows: we transform the Cartesian derivatives (7.10) into derivatives with respect to r, φ, and use the results that arr = {σχχ)φ = 0, σφφ = {σνν)φ = 0,σ,φ = {σΧ})φ = 0, the angle φ being measured from the x-axis. Thus

$$\sigma_{rr} = \frac{1}{r} \frac{\partial \chi}{\partial r} + \frac{1}{r^2} \frac{\partial^2 \chi}{\partial \phi^2}, \quad \sigma_{ss} = \frac{\partial^2 \chi}{\partial r^2}, \quad \sigma_{rs} = -\frac{\partial}{\partial r} \left( \frac{1}{r} \frac{\partial \chi}{\partial \phi} \right).$$

PROBLEM 12. Determine the stress distribution in an infinite elastic medium containing a spherical cavity and subjected to a homogeneous deformation at infinity.

SOLUTION. A general homogeneous deformation can be represented as a combination of a homogeneous hydrostatic extension (or compression) and a homogeneous shear. The former has been considered in Problem 2, so that we need only consider a homogeneous shear.

Let <jlk (0) be the homogeneous stress field which would be found in all space if the cavity were absent: in a pure shear σ ( <sup>ί</sup> (0) = 0. The corresponding displacement vector is denoted by u(0), and we seek the required solution in the form u = u <0) + u(1), where the function u (l) arising from the presence of the cavity is zero at infinity.

Any solution of the biharmonic equation can be written as a linear combination of centrally symmetrical solutions and their spatial derivatives of various orders. The functions r<sup>2</sup> , r, 1, 1/r are independent centrally symmetrical solutions. Hence the most general form of a biharmonic vector u(1), depending only on the components of the constant tensor aik l0) as parameters and vanishing at infinity, is

$$u_i^{(1)} = A\sigma_{ik}^{(0)} \frac{\partial}{\partial x_k} \left( \frac{1}{r} \right) + B\sigma_{il}^{(0)} \frac{\partial^3}{\partial x_i \partial x_k \partial x_l} \left( \frac{1}{r} \right) + C\sigma_{il}^{(0)} \frac{\partial^3}{\partial x_i \partial x_k \partial x_l} r. \quad (1)$$

Substituting this expression in equation (7.4), we obtain

$$(1 - 2\sigma) \frac{\partial^2 u_i}{\partial x_i^2} + \frac{\partial}{\partial x_i} \frac{\partial u_i}{\partial x_i} = [2(1 - 2\sigma)C + (A + 2C)]\sigma_{ii}^{(0)} \frac{\partial^3}{\partial x_i \partial x_i \partial x_i} \frac{1}{r} = 0,$$

$$\begin{aligned} \sigma_{ik} = \sigma_{ik}^{(0)} \left\{ 1 + \frac{5(1-2\sigma)}{7-5\sigma} \left( \frac{R}{r} \right)^3 + \frac{3}{7-5\sigma} \left( \frac{r}{r} \right)^3 \right\} + \\ + \frac{15}{7-5\sigma} \left( \frac{R}{r} \right)^3 \left\{ \sigma - \left( \frac{R}{r} \right)^2 \right\} (\sigma_{ii}^{(0)} n_k n_i + \sigma_{ki}^{(0)} n_i n_k) + \\ + \frac{15}{2(7-5\sigma)} \left( \frac{R}{r} \right)^3 \left\{ -5 + 7 \left( \frac{R}{r} \right)^2 \right\} \sigma_{im}^{(0)} n_i n_m n_i n_k + \\ + \frac{15}{2(7-5\sigma)} \left( \frac{R}{r} \right)^3 \left\{ 1 - 2\sigma - \left( \frac{R}{r} \right)^2 \right\} \delta_{ik} \sigma_{im}^{(0)} n_i n_m. \end{aligned}$$

In order to obtain the stress distribution for arbitrary *alk {0)* (not a pure shear), *aik l0)* in this expression must be replaced by σΛ *{0) -^*δΛσΗ *{0\* and the expression

$$\frac{1}{2} \sigma_{il}^{(0)} \left[ \delta_{ik} + \frac{R^3}{2r^3} (\delta_{ik} - 3n_i n_k) \right]$$

corresponding to a deformation homogeneous at infinity (cf. Problem 2) must be added. We may give here the general formula for the stresses at the surface of the cavity:

$$\sigma_{ik} = \frac{15}{7-5\sigma} \left\{ (1-\sigma)(\sigma_{ik}^{(0)} - \sigma_{il}^{(0)}n_ln_k - \sigma_{kl}^{(0)}n_ln_i) + \right. \\ \left. + \sigma_{lm}^{(0)}n_ln_mn_in_k - \sigma_{\sigma lm}^{(0)}n_ln_m\delta_{ik} + \frac{5\sigma-1}{10}\sigma_{il}^{(0)}(\delta_{ik} - n_ln_k) \right\}.$$

Near the cavity, the stresses considerably exceed the stiesses at infinity, but this extends over only a short distance (the *concentration of stresses).* For example, if the medium is subjected to a homogeneous extension (only σ " (0) different from zero), the greatest stress occurs on the equator of the cavity, where

$$\sigma_{zz} = \frac{27 - 15\sigma}{2(7 - 5\sigma)} \sigma_{zz}^{(0)}.$$

## §8. Equilibrium of an elastic medium bounded by a plane

Let us consider an elastic medium occupying a half-space, i.e. bounded on one side by an infinite plane, and determine the deformation of the medium caused by forces applied to its free surface.f The distribution of these forces need satisfy only one condition: they must vanish at infinity in such a way that there is no deformation at infinity. In such a case the equations of equilibrium can be integrated in a general form (J. Boussinesq 1885).

The equation of equilibrium (7.4) holds throughout the space occupied by the medium:

**grad div 
$$\mathbf{u} + (1 - 2\sigma)\Delta \mathbf{u} = 0$$
.** (8.1)

**grad div u + (1 - 2σ) △ u = 0.** (8.1)

We seek a solution of this equation in the form

**u = f + grad 
$$\phi$$
, (8.2)**

where φ is some scalar and the vector f satisfies Laplace's equation:

$$\Delta \mathbf{f} = \mathbf{0}$$
. (8.3)

whence *A = -* 4C(1 — *a).* Two further relations between the constants *A, B, C* are obtained from the condition at the surface of the cavity: *{aik i0) + aik (l))nk* = 0 for *r = R (R* being the radius of the cavity, the origin at its centre, and η a unit vector parallel to r). A somewhat lengthy calculation, using (1), gives the following values:

$$B = CR^2/5, \quad C = 5R^3(1 + \sigma)/2E(7 - 5\sigma).$$

The final expression for the stress distribution is

t The most direct and regular method of solving this problem is to use Fourier's method on equation (8.1). In that case, however, some fairly complicated integrals have to be calculated. The method given below is based on a number of artificial devices, but the calculations are simpler.

Substituting (8.2) in (8.1), we then obtain the following equation for φ*:* 

$$2(1-\sigma) \triangle \phi = -\text{div } \mathbf{f}. \quad (8.4)$$

We take the free surface of the elastic medium as the xy-plane; the medium is in ζ *>* 0. We write the functions *fx* and *fy* as the z-derivatives of some functions *gx* and *gy\* 

| $f_x = \partial g_x / \partial x$ , | $f_y = \partial g_y / \partial x$ . | (8.5) |
|-------------------------------------|-------------------------------------|-------|
|-------------------------------------|-------------------------------------|-------|

Since *fx* and *fy* are harmonic functions, we can always choose the functions *gx* and *gy* so as to satisfy Laplace's equation:

| $\Delta g_x = 0,$ | $\Delta g_y = 0.$ | (8.6) |
|-------------------|-------------------|-------|
|-------------------|-------------------|-------|

Equation (8.4) then becomes

$$2(1-\sigma) \triangle \phi = -\frac{\partial}{\partial z} \left( \frac{\partial g_x}{\partial x} + \frac{\partial g_y}{\partial y} + f_z \right).$$

Since *gx, gy* and *fz* are harmonic functions, we easily see that a function φ which satisfies this equation can be written as

$$\phi = -\frac{z}{4(1-\sigma)} \left( f_z + \frac{\partial q_x}{\partial x} + \frac{\partial q_y}{\partial y} \right) + \psi, \quad (8.7)$$

where φ is again a harmonic function:

$$\triangle \psi = 0. \tag{8.8}$$

Thus the problem of determining the displacement u reduces to that of finding the functions *gxy gy, fz ,* φ*,* all of which satisfy Laplace's equation.

We shall now write out the boundary conditions which must be satisfied at the free surface of the medium (the plane ζ = 0). Since the unit outward normal vector η is in the negative z-direction, it follows from the general formula (2.9) that *cxz = —* P,. Using for *oik*  the general expression (5.11) and expressing the components of the vector u in terms of the auxiliary quantities *gx, gy,fz* and φ*,* we obtain after a simple calculation the boundary conditions

$$\left[ \frac{\partial^2 g_x}{\partial z^2} \right]_{z=0} + \left[ \frac{\partial}{\partial x} \left\{ \frac{1-2\sigma}{2(1-\sigma)} f_z - \frac{1}{2(1-\sigma)} \left( \frac{\partial g_x}{\partial x} + \frac{\partial g_y}{\partial y} \right) + 2 \frac{\partial \psi}{\partial z} \right\} \right]_{z=0} = -2(1+\sigma) P_x/E, \quad (8.9)$$

$$\left[ \frac{\partial^2 g_y}{\partial z^2} \right]_{z=0} + \left[ \frac{\partial}{\partial v} \left\{ \frac{1-2\sigma}{2(1-\sigma)} f_z - \frac{1}{2(1-\sigma)} \left( \frac{\partial g_x}{\partial x} + \frac{\partial g_y}{\partial y} \right) + 2 \frac{\partial \psi}{\partial z} \right\} \right]_{z=0} = -2(1+\sigma) P_y/E, \quad (8.10)$$

$$\left[ \frac{\partial}{\partial z} \left\{ f_z - \left( \frac{\partial g_x}{\partial x} + \frac{\partial g_y}{\partial y} \right) + 2 \frac{\partial \psi}{\partial z} \right\} \right]_{z=0} = -2(1+\sigma) P_z/E.$$

The components *Px, Py, Pt* of the external forces applied to the surface are given functions of the coordinates χ and *y,* and vanish at infinity.

The formulae by which the auxiliary quantities *gx, gy, ft* and φ were defined do not determine them uniquely. We can therefore impose an arbitrary additional condition on these quantities, and it is convenient to make the quantity in the braces in equations (8.9) vanishif

$$(1 - 2\sigma)f_z - \left(\frac{\partial g_x}{\partial x} + \frac{\partial g_y}{\partial y}\right) + 4(1 - \sigma)\frac{\partial \psi}{\partial z} = 0. \quad (8.11)$$

Then the conditions (8.9) become simply

$$\left[ \frac{\partial^2 g_x}{\partial z^2} \right]_{z=0} = -\frac{2(1+\sigma)}{E} P_x, \quad \left[ \frac{\partial^2 g_y}{\partial z^2} \right]_{z=0} = -\frac{2(1+\sigma)}{E} P_y. \quad (8.12)$$

Equations (8.10)—(8.12) suffice to determine completely the harmonic functions *gx, gy,fz*  and φ*.* 

For simplicity, we shall consider the case where the free surface of an elastic half-space is subjected to a concentrated force F, i.e. one which is applied to an area so small that it can be regarded as a point. The effect of this force is the same as that of surface forces given by Ρ = *FS(x)S(y\* the origin being at the point of application of the force. If we know the solution for a concentrated force, we can immediately find the solution for any force distribution P(x, y). For, if

| $u_i = G_{ik}(x, y, z) F_k$ | (8.13) |
|-----------------------------|--------|
|-----------------------------|--------|

is the displacement due to the action of a concentrated force F applied at the origin, then the displacement caused by forces P(x, *y)* is given by the integralf

$$u_i = \iint G_{ik}(x-x', y-y', z) P_k(x', y') dx' dy'. \quad (8.14)$$

We know from potential theory that a harmonic function / which is zero at infinity and has a given normal derivative *df/dz* on the plane ζ = 0 is given by the formula

$$f(x, y, z) = -\frac{1}{2\pi} \iint \left[ \frac{\partial f(x', y', z)}{\partial z} \right]_{z=0} \frac{dx' dy'}{r},$$

$$r = \sqrt{\{(x - x')^2 + (y - y')^2 + z^2\}}.$$

where

$$r = \sqrt{\{(x - x')^2 + (y - y')^2 + z^2\}}.$$

Since the quantities *dgjdz, dgy/dz* and that in the braces in equation (8.10) satisfy Laplace's equation, while equations (8.10) and (8.12) determine the values of their normal derivatives on the plane ζ = 0, we have

$$f_z - \left( \frac{\partial g_x}{\partial x} + \frac{\partial g_y}{\partial y} \right) + 2 \frac{\partial \psi}{\partial z} = \frac{1 + \sigma}{\pi E} \iint \frac{P_z(x', y')}{r} dx' dy' \\ = \frac{1 + \sigma}{\pi E} \cdot \frac{F_z}{r}, \quad (8.15)$$

$$\frac{\partial g_x}{\partial z} = \frac{1+\sigma}{\pi E} \cdot \frac{F_x}{r}, \quad \frac{\partial g_y}{\partial z} = \frac{1+\sigma}{\pi E} \cdot \frac{F_y}{r}, \quad (8.16)$$

where now *r* = *yj{x2 + y2* -f z2 ).

f We shall not prove here that this condition can in fact be imposed; this follows from the absence of contradiction in the result.

*X* In mathematical terms, *Gik* is the Green's tensor for the equations of equilibrium of a semi-infinite medium.

The expressions for the components of the required vector u involve the derivatives of *gxi gy* with respect to x, *y,* z, but not *g" gy* themselves. To calculate *dgjdx, dgjdy,* we differentiate equations (8.16) with respect to χ and *y* respectively:

$$\frac{\partial^2 g_x}{\partial x \partial z} = -\frac{1+\sigma}{\pi E} \frac{F_{xx}}{r^3}, \quad \frac{\partial^2 g_y}{\partial y \partial z} = -\frac{1+\sigma}{\pi E} \frac{F_{yy}}{r^3}.$$

Now, integrating over ζ from oo to z, we obtain

$$\left. \begin{aligned} \frac{\partial g_x}{\partial x} &= \frac{1+\sigma}{\pi E} \cdot \frac{F_x x}{r(r+z)}, \\ \frac{\partial g_y}{\partial y} &= \frac{1+\sigma}{\pi E} \cdot \frac{F_y y}{r(r+z)}. \end{aligned} \right\} \quad (8.17)$$

We shall not pause to complete the remaining calculations, which are elementary but laborious. We determine *ft* and δψ*/*δζ from equations (8.11), (8.15) and (8.17). Knowing δψ*/*δζ*,* it is easy to calculate δψ*/*δχ and δψ*/dy* by integrating with respect to ζ and then differentiating with respect to χ and *y.* We thus obtain all the quantities needed to calculate the displacement vector from (8.2), (8.5) and (8.7). The following are the final formulae:

$$u_x = \frac{1 + \sigma}{2\pi E} \left\{ \left[ \frac{xz}{r^3} - \frac{(1 - 2\sigma)x}{r(r+z)} \right] F_z + \frac{2(1-\sigma)r+z}{r(r+z)} F_x + \frac{[2r(\sigma r + z) + z^2]x}{r^3(r+z)^2} (xF_x + yF_y) \right\},$$

$$u_y = \frac{1 + \sigma}{2\pi E} \left\{ \left[ \frac{yz}{r^3} - \frac{(1 - 2\sigma)y}{r(r+z)} \right] F_z + \frac{2(1-\sigma)r+z}{r(r+z)} F_y + \frac{[2r(\sigma r + z) + z^2]y}{r^3(r+z)^2} (xF_x + yF_y) \right\}, \quad (8.18)$$

$$u_z = \frac{1 + \sigma}{2\pi E} \left\{ \left[ \frac{2(1-\sigma)}{r} + \frac{z^2}{r^3} \right] F_z + \left[ \frac{1 - 2\sigma}{r(r+z)} + \frac{z}{r^3} \right] (xF_x + yF_y) \right\}.$$

In particular, the displacement of points on the surface of the medium is given by putting z = 0:

$$u_x = \frac{1+\sigma}{2\pi E} \cdot \frac{1}{r} \left\{ -\frac{(1-2\sigma)x}{r} F_z + 2(1-\sigma) F_x + \frac{2\sigma x}{r^2} (xF_x + yF_y) \right\}, \quad \left. \right\} \quad (8.19)$$

$$u_y = \frac{1+\sigma}{2\pi E} \cdot \frac{1}{r} \left\{ -\frac{(1-2\sigma)y}{r} F_z + 2(1-\sigma) F_y + \frac{2\sigma y}{r^2} (xF_x + yF_y) \right\},$$

$$u_z = \frac{1+\sigma}{2\pi E} \cdot \frac{1}{r} \left\{ 2(1-\sigma) F_z + (1-2\sigma) \frac{1}{r} (xF_x + yF_y) \right\}.$$

## PROBLEM

Determine the deformation of an infinite elastic medium when a force F is applied to a small region in it (W. Thomson 1848).t

t The corresponding problem for an arbitrary infinite anisotropic medium has been solved by I. M. Lifshitz and L. N. Rozentsvelg *(Zhurnal eksperimemal'no) i teoreticheskol fiziki* 17, 783. 1947).

$$u_1 = \text{grad } \phi = \frac{1 + \sigma}{8\pi E(1 - \sigma)} \frac{(\mathbf{F} \cdot \mathbf{n}) \mathbf{n} - \mathbf{F}}{r},$$

where η is a unit vector parallel to the position vector r. The final result is

$$\mathbf{u} = \frac{1 + \sigma}{8\pi E(1 - \sigma)} \cdot \frac{(3 - 4\sigma) \mathbf{F} + \mathbf{n}(\mathbf{n} \cdot \mathbf{F})}{r}$$

On putting this formula into the form (8.13) we obtain the Green's tensor for the equations of equilibrium of an infinite isotropic mediunrf

$$\begin{aligned} G_{ik} &= \frac{1+\sigma}{8\pi E(1-\sigma)} [(3-4\sigma)\delta_{ik} + n_i n_k] \frac{1}{r} \\ &= \frac{1}{4\pi \mu} \left[ \frac{\delta_{ik}}{r} - \frac{1}{4(1-\sigma)} \frac{\partial^2 r}{\partial x_i \partial x_k} \right]. \end{aligned}$$

## §9. Solid bodies in contact

Let two solid bodies be in contact at a point which is not a singular point on either surface. Fig. l a shows a cross-section of the two surfaces near the point of contact *0.* The surfaces have a common tangent plane at 0, which we take as the xy-plane. We regard the positive z-direction as being into either body (i.e. in opposite directions for the two bodies) and denote the corresponding coordinates by ζ and *z'.* 

SOLUTION. If we consider the deformation at distances r which are large compared with the dimension of the region where the force is applied, we can suppose that the force is applied at a point. The equation of equilibrium is (cf. (7.2)).

$$\Delta \mathbf{u} + \frac{1}{1-2\alpha} \operatorname{grad} \operatorname{div} \mathbf{u} = -\frac{2(1+\sigma)}{E} \mathbf{F} \delta(\mathbf{r}), \quad (1)$$

where <5(r) = *S(x)S(y)S(z\* the origin being at the point where the force is applied. We seek the solution in the form u = Uo + Ui, where Uo satisfies the Poisson-type equation

$$\Delta \mathbf{u}_0 = -\frac{2(1+\sigma)}{E} \mathbf{F}\delta(\mathbf{r}). \quad (2)$$

We then have for u, the equation

grad div ut + (1 - *2*σ*)* Au , = - grad div Uq. (3)

The solution of equation (2) which vanishes at infinity is Uq = (1 + σ*)¥/2*πΕτ*.* Taking the curl of equation (3), we have Δ curl *ut* = 0. At infinity we must have curl Uj = 0. But a function harmonic in all space and zero at infinity must be zero identically. Thus curl ut = 0, and we can therefore write ut = grad φ*.* From (3) we obtain grad {2(1 - σ) Δ φ + div uo} =0 . Hence it follows that the quantity in braces is a constant, and it must be zero at infinity; we therefore have in all space

$$\Delta \phi = -\frac{\operatorname{div} \mathbf{u}_0}{2(1-\sigma)} = -\frac{1+\sigma}{4\pi E(1-\sigma)} \mathbf{F} \cdot \operatorname{grad} \begin{pmatrix} 1 \\ r \end{pmatrix}.$$

If φ is a solution of the equation Δ ^ *-* 1/r, then

$$\phi = -\frac{1+\sigma}{4\pi E(1-\sigma)} \mathbf{F} \cdot \text{grad } \psi.$$

Taking the solution ψ = *\r,* which has no singularities, we obtain

t The fact that the components of the tensor *Gik* are first-order homogeneous functions of the coordinates x, *y,*  ζ is evident from arguments of homogeneity applied; to the form of equation (1), where the left-hand side is a linear combination of the second derivatives of the components of the vector u, and the right-hand side is a thirdorder homogeneous function (<5(ar) = *a~3 6(r)).* 

This property remains valid in the general case of an arbitrary anisotropic medium.

Near a point of ordinary contact with the xy-plane, the equation of the surface can be written

$$z = \kappa_{\alpha\beta} x_\alpha x_\beta, \quad (9.1)$$

$$z = \kappa_{\alpha\beta} x_\alpha x_\beta, \quad (9.1)$$

where summation is p^nderstood over the values 1, 2, of the repeated suffixes α, β *(xx* = x, x 2 = y), and καβ is a symmetrical tensor of rank two, which characterizes the curvature of the surface: the principal values of the tensor καβ are *l/2Rl* and *l/2R2,* where *Rx* and *R2* are the principal radii of curvature of the surface at the point of contact. A similar relation for the surface of the other body near the point of contact can be written

$$z' = \kappa'_{\alpha\beta} x_\alpha x_\beta. \quad (9.2)$$

Let us now assume that the two bodies are pressed together by applied forces, and approach a short distance fi.f Then a deformation occurs near the original point of contact, and the two bodies will be in contact over a small but finite portion of their surfaces. Let *uz* and *u'z* be the components (along the ζ and z' axes respectively) of the corresponding displacement vectors for points on the surfaces of the two bodies. The broken lines in Fig. l b show the surfaces as they would be in the absence of any deformation, while the continuous lines show the surfaces of the deformed bodies; the letters ζ and z' denote the distances given by equations (9.1) and (9.2). It is seen at once from the figure that the equation

$$(z + u_z) + (z' + u'_z) = h,$$

or

$$(\kappa_{\alpha\beta} + \kappa'_{\alpha\beta})x_\alpha x_\beta + u_z + u'_z = h, \quad (9.3)$$

holds everywhere in the region of contact. At points outside the region of contact, we have

$$z + z' + u_z + u'_z < h.$$

![](_page_29_Figure_14.jpeg)

Fig. 1

t This *contact problem* in the theory of elasticity was first solved by H. Hertz (1882).