The opposite case is that of a deformation which causes a change in the volume of the body but no change in its shape. Each volume element of the body retains its shape also. We have seen in §1 that the tensor of such a deformation is *uik* = constant χ *Sik.* Such a deformation is called a *hydrostatic compression.* 

Any deformation can be represented as the sum of a pure shear and a hydrostatic compression. To do so, we need only use the identity

$$u_{ik} = (u_{ik} - \frac{1}{2}\delta_{ik}u_{ll}) + \frac{1}{2}\delta_{ik}u_{ll}. \quad (4.2)$$

The first term on the right is evidently a pure shear, since the sum of its diagonal terms is zero *(*δα = 3). The second term is a hydrostatic compression.

As a general expression for the free energy of a deformed isotropic body, it is convenient to replace (4.1) by another formula, using this decomposition of an arbitrary deformation into a pure shear and a hydrostatic compression. We take as the two independent scalars of the second degree the sums of the squared components of the two terms in (4.2). Then F becomes!

$$F = \mu(u_{ik} - \frac{1}{2}\delta_{ik}u_{il})^2 + \frac{1}{2}Ku_{il}^2. \quad (4.3)$$

The quantities Κ and *µ* are called respectively the *bulk modulus* or *modulus of hydrostatic compression* (or simply the *modulus of compression)* and the *shear modulus* or *modulus of rigidity.* Κ is related to the Lamtf coefficients by

$$K = \lambda + \frac{3}{2}\mu. \quad (4.4)$$

In a state of thermodynamic equilibrium, the free energy is a minimum. If no external forces act on the body, then *F* as a function of *uik* must have a minimum for *uik* = 0. This means that the quadratic form (4.3) must be positive. If the tensor *uik* is such that *uu* = 0, only the first term remains in (4.3); if, on the other hand, the tensor is of the form *uik =* constant χ *Sik,* then only the second term remains. Hence it follows that a necessary (and evidently sufficient) condition for the form (4.3) to be positive is that each of the coefficients Κ and *µ* be positive. Thus we conclude that the moduli of compression and rigidity are always positive:

$$K > 0, \mu > 0.$$
 (4.5)

We now use the general thermodynamic relation (3.6) to determine the stress tensor. To calculate the derivatives *dF/duik,* we write the total differential d F (for constant temperature):

$$dF = Ku_{il} du_{il} + 2\mu(u_{ik} - \frac{1}{2}u_{il}\delta_{ik})d(u_{ik} - \frac{1}{2}u_{il}\delta_{ik}).$$

In the second term, multiplication of the first parenthesis by *6ik* gives zero, leaving d F *=* Κ*^*άίΛη *+* Ι*µ^-^*δ*^*ΛΐΛ*^* or writing *dun* = *Sikduiky* 

$$dF = [Ku_{ll}\delta_{ik} + 2\mu(u_{ik} - \frac{1}{3}u_{ll}\delta_{ik})] du_{ik}.$$

Hence the stress tensor is

$$\sigma_{ik} = K u_{ll} \delta_{ik} + 2\mu(u_{ik} - \frac{1}{2}\delta_{ik}u_{ll}). \quad (4.6)$$

This expression determines the stress tensor in terms of the strain tensor for an isotropic body. It shows that, if the deformation is a pure shear or a pure hydrostatic compression, the relation between *oik* and *uik* is determined only by the modulus of rigidity or of hydrostatic compression respectively.

t The constant term *F0* is the free energy of the undeformed body, and is of no further interest. We shall therefore omit it, for brevity, taking *F* to be only the free energy of the deformation (the elastic free energy, as it is called).

It is not difficult to obtain the converse formula which expresses *uik* in terms of *aik.* To do so, we find the sum *au* of the diagonal terms. Since this sum is zero for the second term of (4.6), we have σ" = *3Kuih* or

$$u_{ii} = \sigma_{ii}/3K. \quad (4.7)$$

Substituting this expression in (4.6) and so determining *uik9* we find

$$u_{ik} = \delta_{ik} \sigma_{ii}/9K + (\sigma_{ik} - \frac{1}{2}\delta_{ik}\sigma_{ii})/2\mu, \quad (4.8)$$

which gives the strain tensor in terms of the stress tensor.

Equation (4.7) shows that the relative change in volume *(uu)* in any deformation of an isotropic body depends only on the sum *au* of the diagonal components of the stress tensor, and the relation between *uu* and σ <sup>π</sup> is determined only by the modulus of hydrostatic compression. In hydrostatic compression of a body, the stress tensor is *aik = — pSik.* Hence we have in this case, from (4.7),

$$u_{ii} = -p/K. \quad (4.9)$$

Since the deformations are small, *uu* and ρ are small quantities, and we can write the ratio *ujp* of the relative volume change to the pressure in the differential form *(\/V)(dV/dp)T.*  Thus

$$\frac{1}{K} = -\frac{1}{V} \left( \frac{\partial V}{\partial p} \right)_T.$$

The quantity *\/K* is called the *coefficient of hydrostatic compression* (or simply the *coefficient of compression).* 

We see from (4.8) that the strain tensor *uik* is a linear function of the stress tensor *aik.*  That is, the deformation is proportional to the applied forces. This law, valid for small deformations, is called *Hooke's law.-f* 

We may give also a useful form of the expression for the free energy of a deformed body, which is obtained immediately from the fact that F is quadratic in the strain tensor. According to Euler's theorem, *uikdF/duik* = 2F, whence, since *dF/duik = aik,* we have

$$F = \frac{1}{2}\sigma_{ik}u_{ik}. \quad (4.10)$$

If we substitute in this formula the *uik* as linear combinations of the components *aik,* the elastic energy will be represented as a quadratic function of the *aik.* Again applying Euler's theorem, we obtain *aikdF/daik* = 2F, and a comparison with (4.10) shows that

$$u_{ik} = \partial F / \partial \sigma_{ik}. \quad (4.11)$$

It should be emphasized, however, that, whereas the formula *aik = dF/duik* is a general relation of thermodynamics, the inverse formula (4.11) is applicable only if Hooke's law is valid.

## §5. Homogeneous deformations

Let us consider some simple cases of what are called *homogeneous deformations,* i.e. those in which the strain tensor is constant throughout the volume of the body.J For

t Hooke's law is actually applicable to almost all elastic deformations. The reason is that deformations usually cease to be elastic when they are still so small that Hooke's law is a good approximation. Substances such as rubber form an exception.

*X* The six components of the tensor *uik* are not entirely independent, since they are expressed in terms of the derivatives of only three independent functions, the components of the vector u (see §7, Problem 9). But the six constants *uik* can in principle be specified arbitrarily.

example, the hydrostatic compression already considered is a homogeneous deformation. We first consider a *simple extension* (or compression) of a rod. Let the rod be along the z-axis, and let forces be applied to its ends which stretch it in both directions. These forces act uniformly over the end surfaces of the rod; let the force on unit area be p.

Since the deformation is homogeneous, i.e. *uik* is constant through the body, the stress tensor *aik* is also constant, and so it can be determined at once from the boundary conditions (2.8). There is no external force on the sides of the rod, and therefore *aiknk* = 0. Since the unit vector η on the side of the rod is perpendicular to the z-axis, i.e. *nz* = 0, it follows that all the components *aik* except σζζ are zero. On the end surface we have σ21π, = ρ, or σζζ = p.

From the general expression (4.8) which relates the components of the strain and stress tensors, we see that all the components *uik* with *i* φ *k* are zero. For the remaining components we find

$$u_{xx} = u_{yy} = -\frac{1}{3}\left(\frac{1}{2\mu} - \frac{1}{3K}\right)p, \quad u_{zz} = \frac{1}{3}\left(\frac{1}{3K} + \frac{1}{\mu}\right)p. \quad (5.1)$$

The component *uzz* gives the relative lengthening of the rod. The coefficient of ρ is called the *coefficient of extension,* and its reciprocal is the *modulus of extension* or *Young's modulus, E:* 

$$u_{zz} = p/E, \quad (5.2)$$

where

$$E = 9K\mu/(3K + \mu). \quad (5.3)$$

The components *uxx* and *uyy* give the relative compression of the rod in the transverse direction. The ratio of the transverse compression to the longitudinal extension is called *Poisson's ratio,* <r:t

$$u_{xx} = -\sigma u_{zz}, \quad (5.4)$$

where

| $\sigma = \frac{1}{2}(3K - 2\mu)/(3K + \mu).$ | (5.5) |
|-----------------------------------------------|-------|
|-----------------------------------------------|-------|

Since Κ and µ are always positive, Poisson's ratio can vary between - 1 (for Κ *—* 0) and \ (for *µ* = 0). ThusJ

— 
$$-1 \leq \sigma \leq \frac{1}{2}$$
. (5.6)

Finally, the relative increase in the volume of the rod is

$$u_{ii} = p/3K.$$
 (5.7)

The free energy of a stretched rod can be obtained immediately from formula (4.10). Since only the component *azz* is not zero, we have F = *\ozzuzz,* whence

$$F = p^2/2E. \quad (5.8)$$

t The use of *a* to denote Poisson's ratio and *aik* to denote the components of the stress tensor cannot lead to ambiguity, since the latter always have suffixes.

*X* In practice, Poisson's ratio varies only between 0 and\ . There are no substances known for which *a <* 0, i.e. which would expand transversely when stretched longitudinally. It may be mentioned that the inequality σ > 0 corresponds to λ *>* 0, where λ is the Lame' coefficient appearing in (4.1); in other words, both terms in (4.1), as well as in (4.3), are always positive in practice, although this is not thermodynamically necessary. Values of *a* close to \ (e.g. for rubber) correspond to a modulus of rigidity which is small compared with the modulus of compression.

In what follows we shall, as is customary, use Ε and σ instead of Κ and µ. These and the second Lame coefficient are given in terms of Ε and σ by

$$\lambda = E\sigma/(1 - 2\sigma)(1 + \sigma), \quad \mu = E/2(1 + \sigma), \quad K = E/3(1 - 2\sigma). \quad (5.9)$$

We shall write out here the general formulae of §4, with the coefficients expressed in terms of Ε and σ*.* The free energy is

$$F = \frac{E}{2(1+\sigma)} \left( u_{ik}^2 + \frac{\sigma}{1-2\sigma} u_{il}^2 \right). \quad (5.10)$$

The stress tensor is given in terms of the strain tensor by

$$\sigma_{ik} = \frac{E}{1+\sigma} \left( u_{ik} + \frac{\sigma}{1-2\sigma} u_{il} \delta_{ik} \right). \quad (5.11)$$

Conversely,

$$u_{ik} = [(1+\sigma)\sigma_{ik} - \sigma\sigma_{il}\delta_{ik}]/E. \quad (5.12)$$

Since formulae (5.11) and (5.12) are in frequent use, we shall give them also in component form:

$$\sigma_{xx} = \frac{E}{(1+\sigma)(1-2\sigma)} [(1-\sigma)u_{xx} + \sigma(u_{yy} + u_{zz})],$$

$$\sigma_{yy} = \frac{E}{(1+\sigma)(1-2\sigma)} [(1-\sigma)u_{yy} + \sigma(u_{xx} + u_{zz})],$$

$$\sigma_{zz} = \frac{E}{(1+\sigma)(1-2\sigma)} [(1-\sigma)u_{zz} + \sigma(u_{xx} + u_{yy})],$$

$$\sigma_{xy} = \frac{E}{1+\sigma} u_{xy}, \sigma_{xz} = \frac{E}{1+\sigma} u_{xz}, \sigma_{yz} = \frac{E}{1+\sigma} u_{yz},$$
(5.13)

and conversely

$$u_{xx} = \frac{1}{E} [\sigma_{xx} - \sigma(\sigma_{yy} + \sigma_{zz})], \quad u_{yy} = \frac{1}{E} [\sigma_{yy} - \sigma(\sigma_{xx} + \sigma_{zz})], \quad u_{zz} = \frac{1}{E} [\sigma_{zz} - \sigma(\sigma_{xx} + \sigma_{yy})], \quad u_{xy} = \frac{1 + \sigma}{E} \sigma_{xy}, \quad u_{xz} = \frac{1 + \sigma}{E} \sigma_{xz}, \quad u_{yz} = \frac{1 + \sigma}{E} \sigma_{yz}. \quad (5.14)$$

Let us now consider the compression of a rod whose sides are fixed in such a way that they cannot move. The external forces which cause the compression of the rod are applied to its ends and act along its length, which we again take to be along the z-axis. Such a deformation is called a *unilateral compression.* Since the rod is deformed only in the zdirection, only the compcment *uZ2* of *uik* is not zero. Then we have from (5.11)

$$\sigma_{xx} = \sigma_{yy} = \frac{E}{(1+\sigma)(1-2\sigma)} u_{zz}, \quad \sigma_{zz} = \frac{E(1-\sigma)}{(1+\sigma)(1-2\sigma)} u_{zz}.$$

## §6. Deformations with change of temperature

Let us now consider deformations which are accompanied by a change in the temperature of the body; this can occur either as a result of the deformation process itself, or from external causes.

We shall regard as the undeformed state the state of the body in the absence of external forces at some given temperature *T0.* If the body is at a temperature Γ different from *T0,*  then, even if there are no external forces, it will in general be deformed, on account of thermal expansion. In the expansion of the free energy F( *T),* there will therefore be terms linear, as well as quadratic, in the strain tensor. From the components of the tensor *uiki* of rank two, we can form only one linear scalar quantity, the sum u u of its diagonal components. We shall also assume that the temperature change *T—T0* which accompanies the deformation is small. We can then suppose that the coefficient of *uu* in the expansion of F (which must vanish for Τ = Γ0) is simply proportional to the difference Τ *- T0.* Thus we find the free energy to be (instead of (4.3))

$$F(T) = F_0(T) - K\alpha(T - T_0)u_{ii} + \mu(u_{ik} - \frac{1}{2}\delta_{ik}u_{ii})^2 + \frac{1}{2}Ku_{ii}^2, \quad (6.1)$$

where the coefficient of Τ *— T0* has been written as — *KCL.* The quantities µ, Κ and α can here be supposed constant; an allowance for their temperature dependence would lead to terms of higher order.

Differentiating F with respect to we obtain the stress tensor:

$$\sigma_{ik} = -K\alpha(T-T_0)\delta_{ik} + Ku_{il}\delta_{ik} + 2\mu(u_{ik} - \frac{1}{2}\delta_{ik}u_{il}). \quad (6.2)$$

The first term gives the additional stresses caused by the change in temperature. In free thermal expansion of the body (external forces being absent), there can be no internal stresses. Equating *aik* to zero, we find that *uik* is of the form constant χ *Siki* and

$$u_{ll} = \alpha(T - T_0). \quad (6.3)$$

But *uH* is the relative change in volume caused by the deformation. Thus α is just the *thermal expansion coefficient* of the body.

Among the various (thermodynamic) types of deformation, isothermal and adiabatic deformations are of importance. In isothermal deformations, the temperature of the body does not change. Accordingly, we must put Τ *= T0* in (6.1), returning to the usual formulae; the coefficients Κ and µ may therefore be called *isothermal moduli.* 

A deformation is adiabatic if there is no exchange of heat between the various parts of the body (or, of course, between the body and the surrounding medium). The entropy *S*  remains constant. It is the derivative *—dF/dT* of the free energy with respect to

Again denoting the compressing force by ρ *(*σζζ = ρ, which is negative for a compression), we have

| $u_{zz} = p(1+\sigma)(1-2\sigma)/E(1-\sigma)$ | (5.15) |
|-----------------------------------------------|--------|
|-----------------------------------------------|--------|

The coefficient of ρ is called the *coefficient of unilateral compression.* For the transverse stresses we have

$$\sigma_{xx} = \sigma_{yy} = p\sigma/(1-\sigma). \quad (5.16)$$

Finally, the free energy of the rod is

$$F = p^2(1 + \sigma)(1 - 2\sigma)/2E(1 - \sigma). \quad (5.17)$$

where *CP* is the specific heat per unit volume at constant pressure. If *V* is taken to be the volume occupied by matter which before the deformation occupied unit volume, the derivatives *d* K/d7and *d V/dp* give the relative volume changes in heating and compression respectively. That is,

$$(\partial V/\partial T)_p = \alpha, \quad (\partial V/\partial p)_S = -1/K_{\text{ad}}, \quad (\partial V/\partial p)_T = -1/K.$$

Thus we find the relation between the adiabatic and isothermal moduli to bef

$$1/K_{\text{ad}} = 1/K - Ta^2/C_p, \quad \mu_{\text{ad}} = \mu. \quad (6.7)$$

For the adiabatic Young's modulus and Poisson's ratio we easily obtain

$$E_{\text{ad}} = \frac{E}{1 - ET\alpha^2/9C_p}, \quad \sigma_{\text{ad}} = \frac{\sigma + ET\alpha^2/9C_p}{1 - ET\alpha^2/9C_p}. \quad (6.8)$$

In practice, *ETcc2 /Cp* is usually small, and it is therefore sufficiently accurate to put

$$E_{\text{ad}} = E + E^2 T \alpha^2 / 9C_p, \quad \sigma_{\text{ad}} = \sigma + (1 + \sigma) E T \alpha^2 / 9C_p. \quad (6.9)$$

In isothermal deformation, the stress tensor is given in terms of the derivatives of the free energy:

$$\sigma_{ik} = (\partial F / \partial u_{ik})_T.$$

For constant entropy, on the other hand, we have (see (3.6))

$$\sigma_{ik} = (\partial \mathcal{E}/\partial u_{ik})_S,$$

where *S* is the internal energy. Accordingly, the expression analogous to (4.3) determines, for adiabatic deformations, not the free energy but the internal energy per unit volume:

$$\mathcal{E} = \frac{1}{2} K_{ad} u_{i1}^2 + \mu(u_{ik} - \frac{1}{2} u_{ii} \delta_{ik})^2. \quad (6.10)$$

temperature. Differentiating the expression (6.1), we have as far as terms of the first order in *uik* 

$$S(T) = S_0(T) + K\alpha_{ui}. \quad (6.4)$$

Putting *S* constant, we can determine the change of temperature *T-T0* due to the deformation, which is therefore proportional to *uu:* 

$$C_v(T - T_0)/T_0 = -Kau_{ii}. \quad (6.5)$$

Substituting this expression for Τ *— T0* in (6.2), we obtain for *alk* an expression of the usual kind,

$$\sigma_{ik} = K_{ad} u_{ik} \delta_{ik} + 2\mu(u_{ik} - \frac{1}{2}\delta_{ik}u_{il}), \quad (6.6)$$

with the same modulus of rigidity *µ* but a different modulus of compression K ad. The relation between the adiabatic modulus K ad and the ordinary isothermal modulus Κ can also be found directly from the thermodynamic formula

$$\left(\frac{\partial V}{\partial p}\right)_s = \left(\frac{\partial V}{\partial p}\right)_T + \frac{T(\partial V/\partial T)_p^2}{C_p},$$

t To derive these formulae from (6.5) and (6.6), we should have to use also the thermodynamic formula *CP* - CL = *TOL<sup>2</sup> K.* 

## §7. The equations of equilibrium for isotropic bodies

Let us now derive the equations of equilibrium for isotropic solid bodies. To do so, we substitute in the general equations (2.7)

$$\partial \sigma_{ik}/\partial x_k + \rho g_i = 0$$

the expression (5.11) for the stress tensor. We have

$$\frac{\partial \sigma_{ik}}{\partial x_k} = \frac{E\sigma}{(1+\sigma)(1-2\sigma)} \frac{\partial u_{li}}{\partial x_i} + \frac{E}{1+\sigma} \frac{\partial u_{lk}}{\partial x_k}$$

Substituting

$$u_{ik} = \frac{1}{2} \left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} \right),$$

we obtain the equations of equilibrium in the form

$$\frac{E}{2(1+\sigma)} \frac{\partial^2 u_i}{\partial x_i^2} + \frac{E}{2(1+\sigma)(1-2\sigma)} \frac{\partial^2 u_i}{\partial x_i \partial x_i} + \rho g_i = 0. \quad (7.1)$$

These equations can be conveniently rewritten in vector notation. The quantities *d2 ui /dxk 2*  are components of the vector Au, and *dul /dxl* = div u. Thus the equations of equilibrium become

$$\Delta \mathbf{u} + \frac{1}{1-2\sigma} \operatorname{grad} \operatorname{div} \mathbf{u} = -\rho g \frac{2(1+\sigma)}{E}. \quad (7.2)$$

It is sometimes useful to transform this equation by using the vector identity grad div u = Δ u + curl curl u. Then (7.2) becomes

$$\begin{aligned} \text{grad div } \mathbf{u} - \frac{1 - 2\sigma}{2(1 - \sigma)} \text{curl } \mathbf{u} \\ = -\rho \mathbf{g} \frac{(1 + \sigma)(1 - 2\sigma)}{E(1 - \sigma)}. \end{aligned} \quad (7.3)$$

We have written the equations of equilibrium for a uniform gravitational field, since this is the body force most usually encountered in the theory of elasticity. If there are other body forces, the vector *pg* on the right-hand side of the equation must be replaced accordingly.

A very important case is that where the deformation of the body is caused, not by body forces, but by forces applied to its surface. The equation of equilibrium then becomes

| $(1 - 2\sigma) \triangle \mathbf{u} + \text{grad div } \mathbf{u} = 0$ | (7.4) |
|------------------------------------------------------------------------|-------|
|------------------------------------------------------------------------|-------|

or

| $2(1 - \sigma) \text{ grad div } \mathbf{u} - (1 - 2\sigma) \text{ curl curl } \mathbf{u} = 0.$ | (7.5) |
|-------------------------------------------------------------------------------------------------|-------|
|-------------------------------------------------------------------------------------------------|-------|

The external forces appear in the solution only through the boundary conditions.

Taking the divergence of equation (7.4) and using the identity

$$\text{div } \text{grad} \equiv \Delta,$$

we find

$$\triangle \ \mathbf{div} \ \mathbf{u} = 0, \quad (7.6)$$

function. Taking the Laplacian of equation (7.4), we then obtain

$$\triangle \triangle \mathbf{u} = \mathbf{0}, \quad (7.7)$$

i.e. in equilibrium the displacement vector satisfies the *biharmonic equation.* These results remain valid in a uniform gravitational fields (since the right-hand side of equation (7.2) gives zero on differentiation), but not in the general case of external forces which vary through the body.

The fact that the displacement vector satisfies the biharmonic equation does not, of course, mean that the general integral of the equations of equilibrium (in the absence of body forces) is an arbitrary biharmonic vector; it must be remembered that the function u(x, *y, z)* also satisfies the lower-order differential equation (7.4). It is possible, however, to express the general integral of the equations of equilibrium in terms of the derivatives of an arbitrary biharmonic vector (see Problem 10).

If the body is non-uniformly heated, an additional term appears in the equation of equilibrium. The stress tensor must include the term

$$-K\alpha(T - T_0)\delta_{ik}$$

(see (6.2)), and *daik/dxk* accordingly contains a term

$$-K\alpha\partial T/\partial x_i = -[E\alpha/3(1-2\sigma)]\partial T/\partial x_i,$$

The equation of equilibrium thus takes the form

$$\frac{3(1-\sigma)}{1+\sigma} \text{grad div } \mathbf{u} - \frac{3(1-2\sigma)}{2(1+\sigma)} \text{curl curl } \mathbf{u} = \alpha \text{ grad } T. \quad (7.8)$$

l+<7 2(1+σ) 6 v ' Let us consider the particular case of a *plane deformation,* in which one component of the displacement vector (uz) is zero throughout the body, while the components *uxi uy*  depend only on χ and *y.* The components u zz, *uX2, uyz* of the strain tensor then vanish identically, and therefore so do the components σΧ*<sup>2</sup> , ay2* of the stress tensor (but not the longitudinal stress σ22, the existence of which is implied by the constancy of the length of the body in the z-direction).f

Since all quantities are independent of the coordinate z, the equations of equilibrium (in the absence of external body forces) *daik/dxk* = 0 reduce in this case to two equations:

$$\frac{\partial \sigma_{xx}}{\partial x} + \frac{\partial \sigma_{xy}}{\partial y} = 0, \quad \cdot \quad \frac{\partial \sigma_{yx}}{\partial x} + \frac{\partial \sigma_{yy}}{\partial y} = 0. \quad (7.9)$$

The most general functions σχχ*, oxy, ayy* satisfying these equations are of the form

| $\sigma_{xx} = \partial^2 \chi / \partial x^2$ , | $\sigma_{xy} = -\partial^2 \chi / \partial x \partial y$ , | $\sigma_{yy} = \partial^2 \chi / \partial x^2$ , | (7.10) |
|--------------------------------------------------|------------------------------------------------------------|--------------------------------------------------|--------|
|--------------------------------------------------|------------------------------------------------------------|--------------------------------------------------|--------|

where χ is an arbitrary function of χ and *y.* It is easy to obtain an equation which must be satisfied by this function. Such an equation must exist, since the three quantities *oXXi oxy, ayy* can be expressed in terms of the two quantities *uXJ uyy* and are therefore not independent. Using formulae (5.13), we find, for a plane deformation,

$$\sigma_{xx} + \sigma_{yy} = E(u_{xx} + u_{yy})/(1 + \sigma)(1 - 2\sigma).$$

t The use of the theory of functions of a complex variable provides very powerful methods of solving plane problems in the theory of elasticity. See Ν. I. Muskhelishvili, *Some Basic Problems of the Mathematical Theory of Elasticity,* 2nd English ed., P. Noordhoff, Groningen 1963.