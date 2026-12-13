## CHAPTE R 1

## FUNDAMENTAL EQUATIONS

## §1. The strain tensor

TH E mechanics of solid bodies, regarded as continuous media, forms the content of the *theory of elasticity,* f

Under the action of applied forces, solid bodies exhibit deformation to some extent, i.e. they change in shape and volume. The deformation of a body is described mathematically in the following way. The position of any point in the body is defined by its position vector r (with components *xx* = x, x 2 = *y,* x 3 = *z)* in some coordinate system. When the body is deformed, every point in it is in general displaced. Let us consider some particular point; let its position vector before the deformation be r, and after the deformation have a different value r' (with components x',). The displacement of this point due to the deformation is then given by the vector r' — r, which we shall denote by u:

$$u_i = x'_i - x_i. \quad (1.1)$$

The vector u is called the *displacement vector.* The coordinates x', of the displaced point are, of course, functions of the coordinates x, of the point before displacement. The displacement vector is therefore also a function of the coordinates X;. If the vector u is given as a function of x,, the deformation of the body is entirely determined.

When a body is deformed, the distances between its points change. Let us consider two points very close together. If the radius vectoi joining them before the deformation is dx,, the radius vector joining the same two points in the deformed body is dx', = dx, -I- du,. The distance between the points is d/ = >J*(dxx* +dx <sup>2</sup> 2 +dx <sup>3</sup> ) before the deformation, and *dl'* = \*J*(dx\2* + dx' <sup>2</sup> + dx' <sup>3</sup> 2 ) after it. Using the general summation rule, we can write d/ <sup>2</sup> = dx, <sup>2</sup> , d//2 = dx', <sup>2</sup> = (dx, + du,) <sup>2</sup> . Substituting du, = *{dui/dxk)dxki* we can write

$$dl'^2 = dl^2 + 2 \frac{\partial u_i}{\partial x_k} dx_i dx_k + \frac{\partial u_i}{\partial x_k} \frac{\partial u_i}{\partial x_i} dx_k dx_i.$$

Since the summation is taken over both suffixes i and *k* in the second term on the right, this term can be put in the explicitly symmetrical form

$$\left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} \right) dx_i dx_k.$$

In the third term, we interchange the suffixes ί and /. Then *dl'2* takes the final form

$$dl'^2 = dl^2 + 2u_{ik} dx_i dx_k, \quad (1.2)$$

t The basic equations of elasticity theory were established in the 1820s by Cauchy and by Poisson.

where the tensor *uik* is defined as

$$u_{ik} = \frac{1}{2} \left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} + \frac{\partial u_i}{\partial x_i} \frac{\partial u_i}{\partial x_k} \right). \quad (1.3)$$

These expressions give the change in an element of length when the body is deformed. The tensor *uik* is called the *strain tensor.* We see from its definition that it is symmetrical, i.e.

Like any symmetrical tensor, *uik* can be *diagonalized* at any given point. This means that, at any given point, we can ctioose coordinate axes (the *principal axes* of the tensor) in such a way that only the diagonal components *ux l*, u 22, "3 3 of the tensor *uik* are different from zero. These components, the *principal values* of the strain tensor, will be denoted by u(1), M(2 ) uo ) j <sup>t</sup> ^ ^ ΐ ς ΐ fce remembered, of course, that, if the tensor *uik* is diagonalized at any point in the body, it will not in general be diagonal at any other point.

If the strain tensor is diagonalized at a given point, the element of length (1.2) near it becomes

We see that the expression is the sum of three independent terms. This means that the strain in any volume element may be regarded as composed of independent strains in three mutually perpendicular directions, namely those of the principal axes of the strain tensor. Each of these strains is a simple extension (or compression) in the corresponding direction: the length dxi along the first principal axis becomes *dx\* = ^/(l + 2u (1))dx 1, and similarly for the other two axes. The quantity *yj(\* + 2u(i)) — 1 is consequently equal to the relative extension (dx', —dxj/dx, along the ith principal axis.

In almost all cases occurring in practice, the strains are small. This means that the change in any distance in the body is small compared with the distance itself. In other words, the relative extensions are small compared with unity. In what follows we shall suppose that all strains are small.

If a body is subjected to a small deformation, all the components of the strain tensor are small, since they give, as we have seen, the relative changes in lengths in the body. The displacement vector u,, however, may sometimes be large, even for small strains. For example, let us consider a long thin rod. Even for a large deflection, in which the ends of the rod move a considerable distance, the extensions and compressions in the rod itself will be small.

Except in such special cases,t the displacement vector for a small deformation is itself small. For it is evident that a three-dimensional body (i.e. one whose dimension in no direction is small) cannot be deformed in such a way that parts of it move a considerable distance without the occurrence of considerable extensions and compressions in the body.

$$u_{ik} = u_{ki}. \quad (1.4)$$

$$\begin{aligned} dl'^2 &= (\delta_{ik} + 2u_{ik}) dx_i dx_k \\ &= (1 + 2u^{(1)}) dx_1^2 + (1 + 2u^{(2)}) dx_2^2 + (1 + 2u^{(3)}) dx_3^2. \end{aligned}$$

t Which include, besides deformations of thin rods, those of thin plates to form cylindrical surfaces. We have also to exclude the case where the deformation of a three-dimensional body is accompanied by a rotation through a finite angle.

Thin rods will be discussed in Chapter II. In other cases the u, and their derivatives are small for small deformations, and we can therefore neglect the last term in the general expression (1.3), as being of the second order of smallness. Thus, for small deformations, the strain tensor is given by

The relative extensions of the elements of length along the principal axes of the strain tensor (at a given point) are, to within higher-order quantities, >/(l 4- *2u(i)) —* 1 « *u{i\* i.e. they are the principal values of the tensor *uik.* 

Let us consider an infinitesimal volume element *dV,* and find its volume *dV* after the deformation. To do so, we take the principal axes of the strain tensor, at the point considered, as the coordinate axes. Then the elements of length dx <sup>t</sup> , dx 2, dx 3 along these axes become, after the deformation, *dx'l = (\+u(l))dxli* etc. The volume *dV* is the product dx! dx 2 dx 3, while *dV* is dx'! dx , 2 dx' 3. Thus *dV* = d^(l +u (1))( l + u <2)) χ χ (1 + u(3)). Neglecting higher-order terms, we therefore havedK' = *dV(\* + u (1) + u (2) + + u(3)). The sum u (1) + *u{2)* + u (3) of the principal values of a tensor is well known to be invariant, and is equal to the sum of the diagonal components *uu = ux l* + u <sup>2</sup> 2 + u <sup>3</sup> 3 in any coordinate system. Thus

We see that the sum of the diagonal components of the strain tensor is the relative volume change *(dV- dV)/dV.* 

It is often convenient to use the components of the strain tensor in spherical polar or cylindrical polar coordinates. We give here, for reference, the corresponding formulae, which express the components in terms of the derivatives of the components of the displacement vector in the same coordinates. In spherical polar coordinates r, 0, φ*,* we have

$$u_{ik} = \frac{1}{2} \left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} \right). \quad (1.5)$$

| $dV' = dV(1 + u_i)$ . | (1.6) |
|-----------------------|-------|
|-----------------------|-------|

$$\left. \begin{aligned} u_{rr} &= \frac{\partial u_r}{\partial r}, \quad u_{\theta\theta} = \frac{1}{r} \frac{\partial u_\theta}{\partial \theta} + \frac{u_r}{r}, \quad u_{\phi\phi} = \frac{1}{r \sin \theta} \frac{\partial u_\phi}{\partial \phi} + \frac{u_\theta}{r} \cot \theta + \frac{u_r}{r}, \\ 2u_{\phi\phi} &= \frac{1}{r} \left( \frac{\partial u_\phi}{\partial \theta} - u_\phi \cot \theta \right) + \frac{1}{r \sin \theta} \frac{\partial u_\theta}{\partial \phi}, \quad 2u_{r\theta} = \frac{\partial u_\theta}{\partial r} - \frac{u_\theta}{r} + \frac{1}{r} \frac{\partial u_r}{\partial \theta}, \\ 2u_{\phi r} &= \frac{1}{r \sin \theta} \frac{\partial u_r}{\partial \phi} + \frac{\partial u_\phi}{\partial r} - \frac{u_\phi}{r}. \end{aligned} \right\} \quad (1.7)$$

### In cylindrical polar coordinates $r$ , $\phi$ , $z$ ,

$$\begin{aligned} u_{rr} &= \frac{\partial u_r}{\partial r}, \quad u_{\phi\phi} = \frac{1}{r} \frac{\partial u_\phi}{\partial \phi} + \frac{u_r}{r}, \quad u_{zz} = \frac{\partial u_z}{\partial z}, \\ 2u_{\phi z} &= \frac{1}{r} \frac{\partial u_z}{\partial \phi} + \frac{\partial u_\phi}{\partial z}, \quad 2u_{rz} = \frac{\partial u_r}{\partial z} + \frac{\partial u_z}{\partial r}, \\ 2u_{r\phi} &= \frac{\partial u_\phi}{\partial r} - \frac{u_\phi}{r} + \frac{1}{r} \frac{\partial u_r}{\partial \phi}. \end{aligned} \quad (1.8)$$

## §2. The stress tensor

In a body that is not deformed, the arrangement of the molecules corresponds to a state of thermal equilibrium. All parts of the body are in mechanical equilibrium. This means