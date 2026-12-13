We choose the χ and *y* axes to be the principal axes of the tensor κΛβ *+* κ*'*Λβ*.* Denoting the principal values of this tensor by *A* and B, we can rewrite equation (9.3) as

$$Ax^2 + By^2 + u_z + u'_z = h. \quad (9.4)$$

The quantities *A* and Β are related to the radii of curvature *Ru R2* and *R\, R'2* by formulae which will be given without proof:

$$2(A + B) = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R'_1} + \frac{1}{R'_2},$$

$$4(A - B)^2 = \left(\frac{1}{R_1} - \frac{1}{R_2}\right)^2 + \left(\frac{1}{R'_1} - \frac{1}{R'_2}\right)^2 + 2 \cos 2\phi \left(\frac{1}{R_1} - \frac{1}{R_2}\right) \left(\frac{1}{R'_1} - \frac{1}{R'_2}\right),$$

where is the angle between the normal sections whose radii of curvature are *Ri* and *R\.*  The radii of curvature are regarded as positive if the centre of curvature lies within the body concerned, and negative in the contrary case.

We denote by Px(x, *y)* the pressure between the two deformed bodies at points in the region of contact; outside this region, of course, *Px* = 0. To determine the relation between *P2* and the displacements uz, *u'z* , we can with sufficient accuracy regard the surfaces as plane and use the formulae obtained in §8. According to the third of formulae (8.19) and (8.14), the displacement *uz* under the action of normal forces P2(x, *y)* is given by

$$u_z = \frac{1 - \sigma^2}{\pi E} \int \int \frac{P_z(x', y')}{r} dx' dy', \quad (9.5)$$

$$u'_z = \frac{1 - \sigma'^2}{\pi E'} \int \int \frac{P_z(x', y')}{r} dx' dy',$$

where σ, σ*'* and *E, E'* are the Poisson's ratios and the Young's moduli of the two bodies. Since *P2* = 0 outside the region of contact, the integration extends only over this region. It may be noted that, from these formulae, the ratio *uju'2* is constant:

$$u_*/u'_* = (1 - \sigma^2)E'/(1 - \sigma^2)E. \quad (9.6)$$

The relations (9.4) and (9.6) together give the displacements uz, *u\* at every point of the region of contact (although (9.5) and (9.6), of course, relate to points outside that region also).

Substituting the expressions (9.5) in (9.4), we obtain

$$\frac{1}{\pi} \left( \frac{1 - \sigma^2}{E} + \frac{1 - \sigma'^2}{E'} \right) \iint \frac{P_z(x', y')}{r} dx' dy' = h - Ax^2 - By^2. \quad (9.7)$$

This integral equation determines the distribution of the pressure *Pt* over the region of contact. Its solution can be found by analogy with the following results of potential theory. The idea of using this analogy arises as follows: firstly, the integral on the left-hand side of equation (9.7) is of a type commonly found in potential theory, where such integrals give the potential of a charge distribution; secondly, the potential inside a uniformly charged ellipsoid is a quadratic function of the coordinates.

If the ellipsoid *x2 /az* 4- *y2 /b2* + *z2 /c2* = 1 is uniformly charged (with volume charge density p), the potential in the ellipsoid is given by

$$= \pi \rho a b c \int_0^\infty \left\{ 1 - \frac{x^2}{a^2 + \xi} - \frac{y^2}{b^2 + \xi} - \frac{z^2}{c^2 + \xi} \right\} \sqrt{\{(a^2 + \xi)(b^2 + \xi)(c^2 + \xi)\}} d\xi$$

In the limiting case of an ellipsoid which is very much flattened in the z-direction (c 0), we have

$$\phi(x, y) = \pi \rho a b c \int_0^\infty \left\{ 1 - \frac{x^2}{a^2 + \xi} - \frac{y^2}{b^2 + \xi} \right\} \sqrt{\{(a^2 + \xi)(b^2 + \xi)\xi\}} d\xi,$$

in passing to the limit *c* -> 0 we must, of course, put ζ = 0 for points inside the ellipsoid. The potential φ(χ, *y9 z)* can also be written as

$$\phi(x, y, z) = \iiint \frac{\rho \, dx' \, dy' \, dz'}{\sqrt{\{(x-x')^2 + (y-y')^2 + (z-z')^2\}}}$$

where the integration is over the volume of the ellipsoid. In passing to the limit *c -\** 0, we must put ζ = *z'* = 0 in the radicand; integrating over z' between the limits

$$\pm c\sqrt{\{1 - (x'^2/a^2) - (y'^2/b^2)\}},$$

$$\phi(x, y) = 2\rho c \int \frac{dx' dy'}{r} \sqrt{\left(1 - \frac{x'^2}{a^2} - \frac{y'^2}{b^2}\right)},$$

$$r = \sqrt{\{(x - x')^2 + (y - y')^2\}},$$

where

$$x'^2/a^2 + y'^2/b^2 = 1.$$

and the integration is over the area inside the ellipse

$$\begin{aligned} & \iint \frac{dx' dy'}{r} \sqrt{\left(1 - \frac{x'^2}{a^2} - \frac{y'^2}{b^2}\right)} \\ &= \frac{1}{2} \pi ab \int_0^\infty \left(1 - \frac{x^2}{a^2 + \xi} - \frac{y^2}{b^2 + \xi}\right) \frac{d\xi}{\sqrt{\{(a^2 + \xi)(b^2 + \xi)\xi\}}}. \end{aligned} \quad (9.8)$$

Comparing this relation with equation (9.7), we see that the right-hand sides are quadratic functions of χ and *y* of the same form, and the left-hand sides are integrals of the same form. We can therefore deduce immediately that the region of contact (i.e. the region of integration in (9.7)) is bounded by an ellipse of the form

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \tag{9.9}$$

and that the function Px(x, *y)* must be of the form

$$P_z(x, y) = \text{constant} \times \sqrt{\left(1 - \frac{x^2}{a^2} - \frac{y^2}{b^2}\right)}.$$

Taking the constant such that the integral ί i P z dx dy over the region of contact is equal to the given total force F which moves the bodies together, we obtain

$$P_z(x, y) = \frac{3F}{2\pi ab} \sqrt{\left(1 - \frac{x^2}{a^2} - \frac{y^2}{b^2}\right)}. \quad (9.10)$$

This formula gives the distribution of pressure over the area of the region of contact. It may be pointed out that the pressure at the centre of this region is \ times the mean pressure *F/nab.* 

Substituting (9.10) in equation (9.7) and replacing the resulting integral in accordance with (9.8), we obtain

$$\frac{FD}{\pi} \int_0^\infty \left( 1 - \frac{x^2}{a^2 + \xi} - \frac{y^2}{b^2 + \xi} \right) d\xi / \sqrt{\{ (a^2 + \xi)(b^2 + \xi) \} \xi}$$

$$= h - Ax^2 - By^2,$$

where

$$D = \frac{3}{4} \left( \frac{1 - \sigma^2}{E} + \frac{1 - \sigma'^2}{E'} \right).$$

This equation must hold identically for all values of χ and *y* inside the ellipse (9.9); the coefficients of χ and *y* and the free terms must therefore be respectively equal on each side. Hence we find

$$h = \frac{FD}{\pi} \int_0^\infty \frac{d\xi}{\sqrt{\{(a^2 + \xi)(b^2 + \xi)\xi\}}}, \quad (9.11)$$

$$A = \frac{FD}{\pi} \int_0^\infty \frac{d\xi}{(a^2 + \xi) \sqrt{\{(a^2 + \xi)(b^2 + \xi)\xi\}}}, \quad (9.12)$$

$$B = \frac{FD}{\pi} \int_0^\infty \frac{d\xi}{(b^2 + \xi) \sqrt{\{(a^2 + \xi)(b^2 + \xi)\xi\}}}.$$

Equations (9.12) determine the semi-axes *a* and *b* of the region of contact from the given force *F (A* and Β being known for given bodies). The relation (9.11) then gives the distance of approach *h* as a function of the force F. The right-hand sides of these equations involve elliptic integrals.

Thus the problem of bodies in contact can be regarded as completely solved. The form of the surfaces (i.e. the displacements *u2i u\)* outside the region of contact is determined by the same formulae (9.5) and (9.10); the values of the integrals can be found immediately from the analogy with the potential outside a charged ellipsoid. Finally, the formulae of §8 enable us to find also the deformation at various points in the bodies (but only, of course, at distances small compared with the dimensions of the bodies).

Let us apply these formulae to the case of contact between two spheres with radii *R* and R'. Here *A =* Β = 1/2K + *1/2R'.* It is clear from symmetry that *a* = 6, i.e. the region of contact is a circle. From (9.12) we find the radius *a* of this circle to be

$$a = F^{1/3} \{DRR'/(R + R')\}^{1/3}. \quad (9.13)$$

*h* is in this case the difference between the sum *R* + JR' and the distance between the centres of the spheres. From (9.10) we obtain the following relation between F and *h:* 

$$h = F^{2/3} \left[ D^2 \left( \frac{1}{R} + \frac{1}{R'} \right) \right]^{1/3}. \quad (9.14)$$

It should be noticed that *h* is proportional to F 2/3; conversely, the force *F* varies as A3/2. We can write down also the potential energy *U* of the spheres in contact. Since — *F = -dU /dh,* we have

$$U = h^{5/2} \frac{2}{5D} \sqrt{\frac{RR'}{R+R'}}. \quad (9.15)$$

Finally, it may be mentioned that a relation of the form *h* = constant χ F 2/3, or *F =* constant χ Λ3/2, holds not only for spheres but also for other finite bodies in contact. This is easily seen from similarity arguments. If we make the substitution

$$a^2 \rightarrow \alpha a^2, \quad b^2 \rightarrow \alpha b^2, \quad F \rightarrow \alpha^{3/2} F,$$

where a is an arbitrary constant, equations (9.12) remain unchanged. In equation (9.11), the right-hand side is multiplied by a, and so *h* must be replaced by *och* if this equation is to remain unchanged. Hence it follows that F must be proportional to h 3/2.

## PROBLEMS

PROBLEM 1. Determine the time for which two colliding elastic spheres remain in contact.

SOLUTION. In a system of coordinates in which the centre of mass of the two spheres is at rest, the energy before the collision is equal to the kinetic energy of the relative motion *\$µ*ν *2 ,* where υ is the relative velocity of the colliding spheres and *µ* = *m^/im^ + m2)* their reduced mass. During the collision, the total energy is the sum of the kinetic energy, which may be written }µΛ<sup>2</sup> , and the potential energy (9.15). By the law of conservation of energy we have

$$\mu\left(\frac{dh}{dt}\right)^2 + kh^{5/2} = \mu v^2, \quad k = \frac{4}{5D} \sqrt{\frac{RR'}{R + R'}}.$$

The maximum approach *hQ* of the spheres corresponds to the time when their relative velocity *h —* 0, and is *h0*  - (/i//c) 2/V <sup>5</sup> .

The time τ during which the collision takes place (i.e. *h* varies from 0 to *ho* and back) is

$$\tau = 2 \int_0^{h_0} \frac{dh}{\sqrt{(v^2 - kh^{5/2}/\mu)}} = 2 \left( \frac{\mu^2}{k^2 v} \right)^{1/5} \int_0^1 \frac{dx}{\sqrt{(1 - x^{2/5})}},$$

or

$$\tau = \frac{4\sqrt{\pi} \Gamma(2/5)}{5\Gamma(9/10)} \left( \frac{\mu^2}{k_b^2} \right)^{1/5} = 2.94 \left( \frac{\mu^2}{k_b^2} \right)^{1/5}.$$

By using the statical formulae obtained in the text to solve this problem, we have neglected elastic oscillations of the spheres resulting from the collision. If this is legitimate, the velocity ν must be small compared with the velocity of sound. In practice, however, the validity of the theory is limited by the still more stringent requirement that the resulting deformations should not exceed the elastic limit of the substance.

PROBLEM 2. Determine the dimensions of the region of contact and the pressure distribution when two cylinders are pressed together along a generator.

SOLUTION. In this case the region of contact is a narrow strip along the length of the cylinders. Its width *2a* and the pressure distribution across it can be found from the formulae in the text by going to the limit *b/a ->* oo. The pressure distribution will be of the form *Px{x) —* constant χ ^( 1 - *x2 /a2 \* where χ is the coordinate across the strip; normalizing the pressure to give a force *F* per unit length, we obtain

$$P_2(x) = \frac{2F}{\pi a} \sqrt{\left(1 - \frac{x^2}{a^2}\right)}.$$

Substituting this expression in (9.7) and effecting the integration by means of (9.8), we have

$$A = \frac{4DF}{3\pi} \int_0^\infty \frac{d\xi}{(a^2 + \xi)^{3/2} \xi} = \frac{8DF}{3\pi a^2}.$$

0 One of the radii of curvature of a cylindrical surface is infinite, and the other is the radius of the cylinder; in this case, therefore, *A* = 1/2K + 1/2K', Β = 0. We have finally for the width of the region of contact

$$a = \sqrt{\left(\frac{16DF}{3\pi} \cdot \frac{RR'}{R + R'}\right)}.$$

## §10. The elastic properties of crystals

The change in the free energy in isothermal compression of a crystal is, as with isotropic bodies, a quadratic function of the strain tensor. Unlike what happens for isotropic bodies, however, this function contains not just two coefficients, but a larger number of them. The general form of the free energy of a deformed crystal is

$$F = \frac{1}{2} \lambda_{iklm} u_{ik} u_{lm}, \quad (10.1)$$

where *Xiklm* is a tensor of rank four, called the *elastic modulus tensor.* Since the strain tensor is symmetrical, the product *uikulm* is unchanged when the suffixes i, fc, or /, m, or i, / and fc, m, are interchanged. Hence we see that the tensor *XiUm* can be defined so that it has the same symmetry properties:

$$\lambda_{iklm} = \lambda_{kilm} = \lambda_{ikml} = \lambda_{lmik}. \quad (10.2)$$

A simple calculation shows that the number of different components of a tensor of rank four having these symmetry properties is in general 21.f

In accordance with the expression (10.1) for the free energy, the stress tensor for a crystal is given in terms of the strain tensor by

$$\sigma_{ik} = \partial F / \partial u_{ik} = \lambda_{ikm} u_{im}; \quad (10.3)$$

cf. also the last footnote to this section.

If the crystal possesses symmetry, relations exist between the various components of the tensor *Xiklm,* so that the number of independent components is less than 21.

We shall discuss these relations for each possible type of macroscopic symmetry of crystals, i.e. for each of the crystal classes, dividing these into the corresponding crystal systems (see *SP* 1, §§130, 131).

(1) *Triclinic system.* Triclinic symmetry (classes *Cl* and C,) does not place any restrictions on the components of the tensor *XMmi* and the system of coordinates may be chosen arbitrarily as regards the symmetry. All the 21 moduli of elasticity are non-zero and independent. However, the arbitrariness of the choice of coordinate system enables us to impose additional conditions on the components of the tensor *kiklm.* Since the orientation of the coordinate system relative to the body is defined by three quantities (angles of rotation), there can be three such conditions; for example, three of the components may be taken as zero. Then the independent quantities which describe the elastic properties of the crystal will be 18 non-zero moduli and 3 angles defining the orientation of the axes in the crystal.

t Another notation used for *Xiklm* in the literature is λ <sup>φ</sup> with *a* and β taking values from 1 to 6 in correspondence with xx, *yy, zz, yz,* zx, *xy.* 

(2) *Monoclinic system.* Let us consider the class Cs; we take a coordinate system with the xy-plane as the plane otsymmetry. On reflection in this plane, the coordinates undergo the transformation χ χ, *y y,* ζ - ζ . The components of a tensor are transformed as the products of the corresponding coordinates. It is therefore clear that, in the transformation mentioned, all components *XiUm* whose suffixes include ζ an odd number of times (1 or 3) will change sign, while the other components will remain unchanged. By the symmetry of the crystal, however, all quantities characterizing its properties (including all components *XiUm)* must remain unchanged on reflection in the plane of symmetry. Hence it is evident that all components with an odd number of suffixes ζ must be zero. Accordingly, the general expression for the elastic free energy of a crystal belonging to the monoclinic system is

$$F = \frac{1}{2}\lambda_{xxxx}u_{xx}^2 + \frac{1}{2}\lambda_{yyyy}u_{yy}^2 + \frac{1}{2}\lambda_{zzzz}u_{zz}^2 + \lambda_{xyyy}u_{xx}u_{yy} + \lambda_{xxzz}u_{xx}u_{zz} + \lambda_{yyzz}u_{yy}u_{zz} + 2\lambda_{xyxy}u_{xy}^2 + 2\lambda_{zxzz}u_{zz}^2 + 2\lambda_{yyzz}u_{yz}^2 + 2\lambda_{xxxy}u_{xx}u_{xy} + 2\lambda_{yyyx}u_{yy}u_{yx} + 2\lambda_{xyzz}u_{xy}u_{zz} + 4\lambda_{xzyz}u_{xz}u_{yz}. \quad (10.4)$$

This contains 13 independent coefficients. A similar expression is obtained for the class C <sup>2</sup> , and also for the class *C2h,* which contains both symmetry elements (C2 and σΗ*).* In the argument given, however, the direction of only one coordinate axis (that of z) is fixed; those of χ and *y* can have arbitrary directions in the perpendicular plane. This arbitrariness can be used to make one coefficient, say *Xxyxx9* vanish by a suitable choice of axes. Then the 13 quantities which describe the elastic properties of the crystal will be 12 non-zero moduli and one angle defining the orientation of the axes in the xy-plane.

(3) *Orthorhombic system.* In all the classes of this system (C2|>, D <sup>2</sup> , *D2h)* the choice of coordinate axes is determined by the symmetry, and the expression obtained for the free energy is the same for each class.

Let us consider, for example, the class *D2h;* we take the three planes of symmetry as the coordinate planes. Reflections in each of these planes are transformations in which one coordinate changes sign and the other two remain unchanged. It is evident therefore that the only non-zero components *kiklm* are those whose suffixes contain each of x, y, ζ an even number of times; the other components would have to change sign on reflection in some plane of symmetry. Thus the general expression for the free energy in the orthorhombic system is

$$F = \frac{1}{2}\lambda_{xxxx}u_{xx}^2 + \frac{1}{2}\lambda_{yyyy}u_{yy}^2 + \frac{1}{2}\lambda_{zzzz}u_{zz}^2 + \lambda_{xxyy}u_{xx}u_{yy} + \lambda_{xxzz}u_{xx}u_{zz} + \lambda_{yyzz}u_{yy}u_{zz} + 2\lambda_{xyxy}u_{xy}^2 + 2\lambda_{xzxz}u_{xz}^2 + 2\lambda_{yzyz}u_{yz}^2. \quad (10.5)$$

It contains nine moduli of elasticity.

(4) *Tetragonal system.* Let us consider the class *CAv*; we take the axis C 4 as the z-axis, and the χ and *y* axes perpendicular to two of the vertical planes of symmetry. Reflections in these two planes signify tranformations

$$x \rightarrow -x, \quad y \rightarrow y, \quad z \rightarrow z$$

and

$$x \rightarrow x, \quad y \rightarrow -y, \quad z \rightarrow z;$$

all components *Xiklm* with an odd number of like suffixes therefore vanish. Furthermore, a rotation through an angle *in* about the axis *C4* is the transformation

$$x \rightarrow y, \quad y \rightarrow -x, \quad z \rightarrow z.$$

Hence we have

$$\lambda_{xxxx} = \lambda_{yyyy}, \quad \lambda_{xxzz} = \lambda_{yyzz}, \quad \lambda_{xzxz} = \lambda_{yzyz}.$$

The remaining transformations in the class *C4v* do not give any further conditions. Thus the free energy of crystals in the tetragonal system is

$$F = \frac{1}{2}\lambda_{xxxx}(u_{xx}^2 + u_{yy}^2) + \frac{1}{2}\lambda_{zzzz}u_z^2 + \lambda_{xxzz}(u_{xx}u_{zz} + u_{yy}u_{zz}) + \lambda_{xyyy}u_{xx}u_{yy} + 2\lambda_{xyxy}u_{xy}^2 + 2\lambda_{xzxz}(u_{xz}^2 + u_{yz}^2). \quad (10.6)$$

It contains six moduli of elasticity.

A similar result is obtained for those other classes of the tetragonal system where the natural choice of the coordinate axes is determined by symmetry *(D2di D <sup>4</sup> <sup>l</sup> D Ah) .* In the classes C4, S4, C4h, on the other hand, only the choice of the z-axis is unique (along the axis C 4 or S4). The requirements of symmetry then allow a further component *Xxxxy = — kyyyx*  in addition to those which appear in (10.6). These components may be made to vanish by suitably choosing the directions of the χ and *y* axes, and *F* then reduces to the form (10.6).

(5) *Rhombohedral system.* Let us consider the class C3y; we take the third-order axis as the z-axis, and the y-axis perpendicular to one of the vertical planes of symmetry. In order to find the restrictions imposed on the components of the tensor *kiklm* by the presence of the axis C3, it is convenient to make a formal transformation using the complex coordinates ξ = χ + iy, η *=* χ *— iy,* the ζ coordinate remaining unchanged. We transform the tensor *Xiklm* to the new coordinate system also, so that its suffixes take the values ξ*,* η*,* ζ*.*  It is easy to see that, in a rotation through 2π/3 about the axis C3, the new coordinates undergo the transformation ξ*->*ξβ*<sup>2</sup>*κίι*<sup>3</sup> ,* η ->rje~2 \*l/3, ζ - • ζ . By symmetry only those components *Xikim* which are unchanged by this transformation can be different from zero. These components are evidently the ones whose suffixes contain ξ three times, or η three times (since e <sup>2</sup> \* ,/3) <sup>3</sup> = *e2ni* = 1), or ξ and η the same number of times (since e 2iii ^ e~ 2iti ^ = 1), i.e. λζζζζ*,* λξηξη*<sup>&</sup>gt;* λξξηψ λξηζζ*<sup>9</sup>* λξζηζ*,* λξξξζ*,* ληηηζ*.* Furthermore, a reflection in the symmetry plane perpendicular to the y-axis gives the transformation χ -+ χ, *y -\* — y,* ζ ζ, or ξ η*,*  η -»<!;. Since λξξξζ becomes ληηηζ in this transformation, these two components must be equal. Thus crystals of the rhombohedral system have only six moduli of elasticity. In order to obtain an expression for the free energy, we must form the sum *2^ikimu nMim-> ^*  which the suffixes take the values ξ*,* η*,* ζ; since *F* is to be expressed in terms of the components of the strain tensor in the coordinates x, y, z, we must express in terms of these the components in the coordinates ξ*,* η*,* ζ*.* This is easily done by using the fact that the components of the tensor *uik* transform as the products of the corresponding coordinates. For example, since

$$\xi^2 = (x + iy)^2 = x^2 - y^2 + 2ixy,$$

it follows that

$$u_{\xi\xi} = u_{xx} - u_{yy} + 2iu_{xy}.$$

Consequently, the expression for *F* is found to be

$$F = \frac{1}{2}\lambda_{zzzz}u_{zz}^2 + 2\lambda_{\zeta\eta\zeta\eta}(u_{xx} + u_{yy})^2 + \lambda_{\zeta\zeta\eta\eta}\{(u_{xx} - u_{yy})^2 + 4u_{xy}^2\} + 2\lambda_{\zeta\eta zz}(u_{xx} + u_{yy})u_{zz} + 4\lambda_{\zeta\zeta z\eta}(u_{xz}^2 + u_{yz}^2) + 4\lambda_{\zeta\zeta\zeta\zeta}\{(u_{xx} - u_{yy})u_{xz} - 2u_{xy}u_{yz}\}. \quad (10.7)$$

This contains 6 independent coefficients. A similar result is obtained for the classes D 3 and D 3d, but in the classes C 3 and *S6*, where the choice of the χ and *y* axes remains arbitrary, requirements of symmetry allow also a non-zero value of the difference λξζξζ *—* ληηηχ*.* This, however, can be made to vanish by a suitable choice of the χ and *y* axes.

(6) *Hexagonal system.* Let us consider the class C6; we take the sixth-order axis as the zaxis, and again use the coordinates ξ *=* χ *+ iy,* η *=* χ *— iy.* In a rotation through an angle *j*π about the z-axis, the coordinates ξ*,* η undergo the transformation ξ £e\*,/3, η *-•* ηβ*~*<sup>η</sup> *13 .* Hence we see that only those components AiWm are non-zero which contain the same number of suffixes ξ and η*.* These are λ ζζζζ, λξηξη*,* λξξηη*,* λξηζζ*,* λξζηζ*.* Other symmetry elements in the hexagonal system give no further restrictions. There are therefore only five moduli of elasticity. The free energy is

$$F = \frac{1}{2} \lambda_{zzzz} u_{zz}^2 + 2 \lambda_{\xi\eta\xi\eta} (u_{xx} + u_{yy})^2 + \lambda_{\xi\xi\eta\eta} [(u_{xx} - u_{yy})^2 + 4u_{xy}^2] + 2 \lambda_{\xi\eta\etaz} u_{zz} (u_{xx} + u_{yy}) + 4 \lambda_{\xiz\etaz} (u_{xz}^2 + u_{yz}^2). \quad (10.8)$$

It should be noticed that a deformation in the xy-plane (for which *uxx, uyy* and *uxy* are non-zero) is determined by only two moduli of elasticity, as for an isotropic body; that is, the elastic properties of a hexagonal crystal are isotropic in the plane perpendicular to the sixth-order axis.

For this reason the choice of axis directions in this plane is unimportant and does not affect the form of F. The expression (10.8) therefore applies to all classes of the hexagonal system.

(7) *Cubic system.* We take the axes along the three fourth-order axes of the cubic system. Since there is tetragonal symmetry (with the fourth-order axis in the z-direction), the number of different components of the tensor *Xiklm* is limited to at most the following six: λχχχχ*\** λχχχχ*,* λΧΧΖ*2, kxxyy, kxyxyi* λχζχχ*.1[* Rotations through *\n* about the χ and *y* axes give respectively the transformations χ -• χ, *y* -• — ζ, ζ *-+ y,* and χ -+ ζ, *y* -• y, ζ -> — χ. The components listed are therefore equal in successive pairs. Thus there remain only three different moduli of elasticity. The free energy of crystals of the cubic system is

$$F = \frac{1}{2} \lambda_{xxxx} (u_{xx}^2 + u_{yy}^2 + u_{zz}^2) + \lambda_{xxyy} (u_{xx} u_{yy} + u_{xx} u_{zz} + u_{yy} u_{zz}) + 2 \lambda_{xyxy} (u_{xy}^2 + u_{yz}^2 + u_{zz}^2). \quad (10.9)$$

We may recapitulate the number of independent parameters (elastic moduli or angles defining the orientation of axes in the crystal) for the classes of the various systems:

| Triclinic                | 21 | Rhombohedral (C3, S6)         | 7 |
|--------------------------|----|-------------------------------|---|
| Monoclinic               | 13 | Rhombohedral (C3u, D 3 , D3d) | 6 |
| Orthorhombic             | 9  | Hexagonal                     | 5 |
| Tetragonal (C4, S4> C4„) | 7  | Cubic                         | 3 |
| Tetragonal (C4„ D 2 d,   |    |                               |   |
| D* >                     | 6  |                               |   |

The least number of non-zero moduli that is possible by suitable choice of the coordinate axes is the same for all the classes in each system:

| Triclinic    | 18 | Rhombohedral | 6 |
|--------------|----|--------------|---|
| Monoclinic   | 12 | Hexagonal    | 5 |
| Orthorhombic | 9  | Cubic        | 3 |
| Tetragonal   | 6  |              |   |

t In the cubic classes Γ and *Td* there are no fourth-order axes. The same result is, however, obtained in these cases by considering the third-order axes, rotations about which convert the x, y, ζ axes into one another.

All the above discussion relates, of course, to single crystals. Polycrystalline bodies whose component crystallites (grains) are sufficiently small may be regarded as isotropic bodies (since we are concerned with deformations in regions large compared with the dimensions of the crystallites). Like any isotropic body, a polycrystal has only two moduli of elasticity. It might be thought at first sight that these moduli could be obtained from those of the individual crystallites by simple averaging. This is not so, however. If we regard the deformation of a polycrystal as the result of a deformation of its component crystallites, it would in principle be necessary to solve the equations of equilibrium for every crystallite, taking into account the appropriate boundary conditions at their surfaces of separation. Hence we see that the relation between the elastic properties of the whole crystal and those of its component crystallites depends on the actual form of the latter and the amount of correlation of their mutual orientations. There is therefore no general relation between the moduli of elasticity of a polycrystal and those of a single crystal of the same substance.

The moduli of an isotropic polycrystal can be calculated with fair accuracy from those of a single crystal only when the elastic properties of the single crystal are nearly isotropic^ In a first approximation, the moduli of elasticity of the polycrystal can then simply be put equal to the "isotropic part" of the moduli of the single crystal. In the next approximation, terms appear which are quadratic in the small "anisotropic part" of these moduli. It is foundj that these correction terms are independent of the shape of the crystallites and of the correlation of their orientations, and can be calculated in a general form.

Finally, let us consider the thermal expansion of crystals. In isotropic bodies, the thermal expansion is the same in every direction, so that the strain tensor in free thermal expansion is (see §6) *uik* = *%OL(T— T0)Sik,* where α is the thermal expansion coefficient. In crystals, however, we must put

$$u_{ik} = \frac{1}{3} \alpha_{ik} (T - T_0), \quad (10.10)$$

where *CCIK* is a tensor of rank two, symmetrical in the suffixes *i* and *k.* Let us calculate the number of independent components of this tensor in crystals of the various systems. The simplest way of doing this is to use the result of tensor algebra that to every symmetrical tensor of rank two there corresponds a *tensor ellipsoid* ξ*.* It follows at once from considerations of symmetry that, for triclinic, monoclinic and orthorhombic symmetry, the tensor ellipsoid has three axes of different length. For tetragonal, rhombohedral and hexagonal symmetry, on the other hand, we have an ellipsoid of revolution (with its axis of symmetry along the axes C4, C 3 and C6 respectively). Finally, for cubic symmetry the ellipsoid becomes a sphere. An ellipsoid of three axes is determined by three quantities, an ellipsoid of revolution by two, and a sphere by one (the radius). Thus the number of independent components of the tensor *OCIK* in crystals of the various'systems is as follows: triclinic, monoclinic and orthorhombic, 3; tetragonal, rhombohedral and hexagonal, 2; cubic, 1.

Crystals of the first three systems are said io be *biaxial,* and those of the second three systems *uniaxial.* It should be noticed that the thermal expansion of crystals of the cubic system is determined by one quantity only, i.e. they behave in this respect as isotropic bodies.

t For example, a measure of the anisotropy of the elastic properties of a cubic crystal is the difference λχχχχ *- Kxyy - 2*λχ*>.*χ*>.;* if this is zero, then (10.9) reduces to the expression (4.3) for the elastic energy of an isotropic body.

*X* I. M. Lifshitz and L. N. Rozentsveig, *Zhurnal oksperimentarnoi i teoreticheskoi fiziki* 16, 967, 1946.

<sup>§</sup> Determined by the equation a ux,x k = 1.

## PROBLEMS

PROBLEM 1. Express the elastic energy of a hexagonal crystal in terms of the elastic moduli Χ Μ *"* in the coordinates x, y, ζ (the x-axis being the sixth-order axis).

SOLUTION. For a general (not orthogonal) transformation of the coordinates, we have to distinguish the contravariant and covariant components of vectors and tensors, which are respectively transformed as the coordinates x' themselves (and denoted by superscripts) and as the differentiation operators *d/dxl* (and denoted by subscripts). The scalar (10.1) is then to be written as

$$F = \frac{1}{2} \lambda_{iklm} u^{ik} u^{lm}.$$

In the expressions (10.8) and (10.9), the components are transformed as contravariant ones. To establish the relation between the components *XiUm* in the coordinates ξ*,* η*,* ζ and χ, y, ζ, they are to be regarded as covariant; in Cartesian coordinates the two sets are of course the same. For the transformation of (10.7),

$$\frac{\partial}{\partial x} = \frac{\partial}{\partial \xi} + \frac{\partial}{\partial \eta}, \quad \frac{\partial}{\partial y} = i \left( \frac{\partial}{\partial \xi} - \frac{\partial}{\partial \eta} \right).$$

Transforming the *XiUm* as products of these operators gives

$$\lambda_{xxxx} = \lambda_{yyyy} = 4\lambda_{\zeta\eta\zeta\eta} + 2\lambda_{\zeta\zeta\eta\eta},$$

$$\lambda_{xyxy} = 2\lambda_{\zeta\zeta\eta\eta}$$
,

$$\lambda_{xxyy} = 4\lambda_{\zeta\eta\zeta\eta} - 2\lambda_{\zeta\zeta\eta\eta},$$

$$\lambda_{xxzz} = \lambda_{yyzz} = 2\lambda_{\zeta\eta zz},$$

$$\lambda_{xzxz} = \lambda_{yzyz} = 2\lambda_{\zeta z\eta z}.$$

The free energy (10.8) in terms of these moduli is

$$F = \frac{1}{2}\lambda_{xxxx}(u_{xx} + u_{yy})^2 + \frac{1}{2}\lambda_{zzzz}u_{zz}^2 + \lambda_{xxxz}(u_{xx} + u_{yy})u_{zz} + 2\lambda_{xxxz}(u_{xz}^2 + u_{yz}^2) + (\lambda_{xxxx} - \lambda_{xxyy})(u_{xy}^2 - u_{xz}u_{yy}).$$

PROBLEM 2. Find the conditions for the elastic energy of a cubic crystal to be positive.

SOLUTION. The first two terms in,(10.9) constitute a quadratic form in the three independent variables *uxx, uyy,* u". The conditions for this to be positive are that the determinant of its coefficients, one of the minors, and >Lxxx be positive. The third term in (10.9) must be positive also. These conditions give the inequalities

$$\lambda_1 > 0, \quad \lambda_3 > 0, \quad -\frac{1}{2}\lambda_1 < \lambda_2 < \lambda_1,$$

where Χχ *—* ΧχΧΧΧ*<sup>&</sup>gt;* Χι *~ ^ xxyy , X\$ — XxyXy* 

PROBLEM 3. Determine the dependence of the Young's modulus of a cubic crystal on the direction in it.

SOLUTION. We take coordinate axes along the edges of the cube. Let the axis of a rod cut from the crystal be along a unit vector n. The stress tensor in the stretched rod must satisfy the following conditions: (1) *aiknk = pniy*  where ρ is the tensile force on unit area of the ends of the rod (condition at the ends of the rod); (2) for dircctioi. perpendicular to n, *aiktk -* 0 (condition on the sides of the rod). Such a tensor must have the form *aik* = pn,nk. Calculating the components *aik* by differentiating (10.9),t and comparing them with *aik* = pn,nk, we find the components of the strain tensor to be

$$u_{xx} = p \frac{(\lambda_1 + 2\lambda_2)n_x^2 - \lambda_2}{(\lambda_1 - \lambda_2)(\lambda_1 + 2\lambda_2)}, \quad u_{xy} = p \frac{n_x n_y}{2\lambda_3},$$

and similarly for the remaining components.

The relative elongation of the rod is u = (d/' -d/)/d/ , where d/' is given by (1.2) and dx,/d/ = For small deformations this gives u = Ι^Λ,Π\*. The Young's modulus is determined as the proportionality factor in ρ = £u, and is found to be given by

$$\frac{1}{E} = \frac{\lambda_1 + \lambda_2}{(\lambda_1 + 2\lambda_2)(\lambda_1 - \lambda_2)} + \left( \frac{1}{\lambda_3} - \frac{2}{\lambda_1 - \lambda_2} \right) (n_x^2 n_y^2 + n_x^2 n_z^2 + n_y^2 n_z^2).$$

Ε *(Xi +2X2)(Xl -X2)* U Ai -W <sup>1</sup> ' ' Ε has extremum values in the directions of the edges (the x, y, ζ axes) and the body diagonals of the cube. Along the edges,

$$E = (\lambda_1 + 2\lambda_2)(\lambda_1 - \lambda_2)/(\lambda_1 + \lambda_2).$$

Ε *= {*λι *+2*λ*2)[*λι *-*λ*2)/{*λι *+*λ*2).*  The transverse compression of the rod is *uxx = uyy = - auxx = - cu,* where σ = Χ*2/(*Χι + *X2)* acts as Poisson's ratio. According to the inequalities derived in Problem 2, - 1 < σ *<* i

t If *olk* is calculated not directly from *aik* = *Xiklmulm* but by differentiating a specific expression for *F,* the derivatives with respect to utt with *i* Φ *k* give doubled values for σΛ*.* This is because the formula *aik = dF/du^* is meaningful only as an expression of the fact that dF = σΛά*\*ΑΛ, and in the sum *aikduik* the terms in the differentials dua of each component with i Φ *k* of the symmetrical tensor *uik* appear twice.