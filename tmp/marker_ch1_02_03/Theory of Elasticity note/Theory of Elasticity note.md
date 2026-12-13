Thin rods will be discussed in Chapter II. In other cases the u, and their derivatives are small for small deformations, and we can therefore neglect the last term in the general expression (1.3), as being of the second order of smallness. Thus, for small deformations, the strain tensor is given by

The relative extensions of the elements of length along the principal axes of the strain tensor (at a given point) are, to within higher-order quantities, >/(l 4- *2u(i)) —* 1 « *u{i\* i.e. they are the principal values of the tensor *uik.* 

Let us consider an infinitesimal volume element *dV,* and find its volume *dV* after the deformation. To do so, we take the principal axes of the strain tensor, at the point considered, as the coordinate axes. Then the elements of length dx <sup>t</sup> , dx 2, dx 3 along these axes become, after the deformation, *dx'l = (\+u(l))dxli* etc. The volume *dV* is the product dx! dx 2 dx 3, while *dV* is dx'! dx , 2 dx' 3. Thus *dV* = d^(l +u (1))( l + u <2)) χ χ (1 + u(3)). Neglecting higher-order terms, we therefore havedK' = *dV(\* + u (1) + u (2) + + u(3)). The sum u (1) + *u{2)* + u (3) of the principal values of a tensor is well known to be invariant, and is equal to the sum of the diagonal components *uu = ux l* + u <sup>2</sup> 2 + u <sup>3</sup> 3 in any coordinate system. Thus

We see that the sum of the diagonal components of the strain tensor is the relative volume change *(dV- dV)/dV.* 

It is often convenient to use the components of the strain tensor in spherical polar or cylindrical polar coordinates. We give here, for reference, the corresponding formulae, which express the components in terms of the derivatives of the components of the displacement vector in the same coordinates. In spherical polar coordinates r, 0, φ*,* we have

$$u_{ik} = \frac{1}{2} \left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} \right). \quad (1.5)$$

| $dV' = dV(1 + u_i)$ . | (1.6) |
|-----------------------|-------|
|-----------------------|-------|

$$u_{rr} = \frac{\partial u_r}{\partial r}, \quad u_{\theta\theta} = \frac{1}{r} \frac{\partial u_\theta}{\partial \theta} + \frac{u_r}{r}, \quad u_{\phi\phi} = \frac{1}{r \sin \theta} \frac{\partial u_\phi}{\partial \phi} + \frac{u_r}{r} \cot \theta + \frac{u_r}{r},$$

$$2u_{\theta\phi} = \frac{1}{r} \left( \frac{\partial u_\phi}{\partial \theta} - u_\phi \cot \theta \right) + \frac{1}{r \sin \theta} \frac{\partial u_\theta}{\partial \phi}, \quad 2u_{r\theta} = \frac{\partial u_\theta}{\partial r} - \frac{u_\theta}{r} + \frac{1}{r} \frac{\partial u_r}{\partial \theta},$$

$$2u_{\phi r} = \frac{1}{r \sin \theta} \frac{\partial u_r}{\partial \phi} + \frac{\partial u_\phi}{\partial r} - \frac{u_\phi}{r}.$$
(1.7)

In cylindrical polar coordinates r, φ*,* ζ,

$$\begin{aligned} u_{rr} &= \frac{\partial u_r}{\partial r}, \quad u_{\phi\phi} = \frac{1}{r} \frac{\partial u_\phi}{\partial \phi} + \frac{u_r}{r}, \quad u_{zz} = \frac{\partial u_z}{\partial z}, \\ 2u_{\phi z} &= \frac{1}{r} \frac{\partial u_z}{\partial \phi} + \frac{\partial u_\phi}{\partial z}, \quad 2u_{rz} = \frac{\partial u_r}{\partial z} + \frac{\partial u_z}{\partial r}, \\ 2u_{r\phi} &= \frac{\partial u_\phi}{\partial r} - \frac{u_\phi}{r} + \frac{1}{r} \frac{\partial u_r}{\partial \phi}. \end{aligned} \quad (1.8)$$

## §2. The stress tensor

In a body that is not deformed, the arrangement of the molecules corresponds to a state of thermal equilibrium. All parts of the body are in mechanical equilibrium. This means that, if some portion of the body is considered, the resultant of the forces on that portion is zero.

When a deformation occurs, the airangement of the molecules is changed, and the body ceases to be in its original state of equilibrium. Forces therefore arise which tend to return the body to equilibrium. These internal forces which occur when a body is deformed are called *internal stresses.* If no deformation occurs, there are no internal stresses.

The internal stresses are due to molecular forces, i.e. the forces of interaction between the molecules. An important fact in the theory of elasticity is that the molecular forces have a very short range of action. Their effect extends only to the neighbourhood of the molecule exerting them, over a distance of the same order as that between the molecules, whereas in the theory of elasticity, which is a macroscopic theory, the only distances considered are those large compared with the distances between the molecules. The range of action of the molecular forces should therefore be taken as zero in the theory of elasticity. We can say that the forces which cause the internal stresses are, as regards the theory of elasticity, "near-action" forces, which act from any point only to neighbouring points. Hence it follows that the forces exerted on any part of the body by surrounding parts act only on the surface of this part.

The following reservation should be made here. The above assertion is not valid in cases where the deformation of the body results in macroscopic electric fields in it (pyroelectric and piezoelectric bodies). Such bodies are discussed in *ECM.* 

Let us consider the total force on some portion of the body. Firstly, this total force is equal to the sum of all the forces on all the volume elements in that portion of the body, i.e. it can be written as the volume integral j Fd K where F is the force per unit volume and Fd *V* the force on the volume element d *V.* Secondly, the forces with which various parts of the portion considered act on one another cannot give anything but zero in the total resultant force, since they cancel by Newton's third law. The required total force can therefore be regarded as the sum of the forces exerted on the given portion of the body by the portions surrounding it. From above, however, these forces act on the surface of that portion, and so the resultant force can be represented as the sum of forces acting on all the surface elements, i.e. as an integral over the surface.

Thus, for any portion of the body, each of the three components *\ Ft d V* of the resultant of all the internal stresses can be transformed into an integral over the surface. As we know from vector analysis, the integral of a scalar over an arbitrary volume can be transformed into an integral over the surface if the scalar is the divergence of a vector. In the present case we have the integral of a vector, and not of a scalar. Hence the vector F, must be the divergence of a tensor of rank two, i.e. be of the form

$$F_i = \partial \sigma_{ik} / \partial x_k. \quad (2.1)$$

Then the force on any volume can be written as an integral over the closed surface bounding that volume:f

t The vector df is along the normal outward from the closed surface. The integral over a closed surface is transformed into one over the volume enclosed by the surface by replacing the surface element d/ by the operator *dVd/dXi.* 

Strictly speaking, to determine the total force on a deformed portion of the body we should integrate, not over the old coordinates *xiy* but over the coordinates x',- of the points of the deformed body. The derivatives (2.1) should therefore be taken wjth respect to x',. However, in view of the smallness of the deformation, the derivatives with respect to x, and x', differ only by higher-order quantities, and so the derivatives can be taken with respect to the coordinates x,.

$$\int F_i \, dV = \int \frac{\partial \sigma_{ik}}{\partial x_k} \, dV = \oint \sigma_{ik} \, df_k. \quad (2.2)$$

The tensor *aik* is called the *stress tensor.* As we see from (2.2), *aikdfk* is the ith component of the force on the surface element df. By taking elements of area in the planes of xy, *yz9 zx,*  we find that the component *aik* of the stress tensor is the ith component of the force on unit area perpendicular to the xk-axis. For instance, the force on unit area perpendicular to the x-axis, normal to the area (i.e. along the x-axis), is σχχ*,* and the tangential forces (along the *y*  and ζ axes) are *ayx* and σζχ*.* 

The following remark should be made concerning the sign of the force *cikdfk.* The surface integral in (2.2) is the force exerted on the volume enclosed by the surface by the surrounding parts of the body. The force which this volume exerts on the surface surrounding it is the same with the opposite sign. Hence, for example, the force exerted by the internal stresses on the surface of the body itself is — *foikdfk,* where the integral is taken over the surface of the body and df is along the outward normal.

Let us determine the moment of the forces on a portion of the body. The moment of the force F can be written as an antisymmetrical tensor of rank two, whose components are *Ft xk — Fkxh* where x, are the coordinates of the point where the force is applied.f Hence the moment of the forces on the volume element d *V* is *{Fxxk — Fkxt )d V,* and the moment of the forces on the whole volume is *Mik =* j(F,xfc —Ffcx,)dK Like the total force on any volume, this moment can be expressed as an integral over the surface bounding the volume. Substituting the expression (2.1) for *Fh* we find

$$\begin{aligned} M_{ik} &= \int \left( \frac{\partial \sigma_{il}}{\partial x_l} x_k - \frac{\partial \sigma_{kl}}{\partial x_l} x_i \right) dV \\ &= \int \frac{\partial(\sigma_{il} x_k - \sigma_{kl} x_i)}{\partial x_l} dV - \int \left( \sigma_{il} \frac{\partial x_k}{\partial x_l} - \sigma_{kl} \frac{\partial x_i}{\partial x_l} \right) dV. \end{aligned}$$

In the second term we use the fact that the derivative of a coordinate with respect to itself is unity, and with respect to another coordinate is zero (since the three coordinates are independent variables); thus *dxk/dxt = Skh* where *dkl* is the unit tensor. In the first term, the integrand is the divergence of a tensor; the integral can be transformed into one over the surface. The result is

$$M_{ik} = \oint (\sigma_{ii} x_k - \sigma_{ki} x_i) df_i + \int (\sigma_{ki} - \sigma_{ik}) dV. \quad (2.3)$$

The tensor *Mik* will be an integral over the surface alone if the stress tensor is symmetrical:

$$\sigma_{ik} = \sigma_{ki}$$
, (2.4)

so that the volume integral vanishes; the basis for this important statement will be further

t The moment of the force F is defined as the vector product Fxr , and we know from vector analysis that the components of a vector product form an antisymmetrical tensor of rank two as written here.

$$\int \frac{\partial \sigma_{il}}{\partial x_l} x_k \, dV = \int \frac{\partial (\sigma_{il} x_k)}{\partial x_l} dV - \int \sigma_{il} \frac{\partial x_k}{\partial x_l} dV = 0.$$

The first integral on the right is transformed into a surface integral; in the second integral we put *dxk/dxt = Skl.* The result is *§cilxkdf, -\aikdV* = 0. Substituting (2.9) in the first

discussed at the end of the section. The moment of the forces on a portion of the body can then be written simply as

$$M_{ik} = \int (F_i x_i - F_k x_i) dV = \oint (\sigma_{ii} x_k - \sigma_{ki} x_i) df_i. \quad (2.5)$$

It is easy to find the stress tensor for a body undergoing uniform compression from all sides *(hydrostatic* compression). I η this case a pressure of the same magnitude acts on every unit area on the surface of the body, and its direction is along the inward normal. If this pressure is denoted by p, a force - *pdf* acts on the surface element *df.* This force, in terms of the stress tensor, must be *aikdfk.* Writing *-pdf = — pSikdfk,* we see that the stress tensor in hydrostatic compression is

$$\sigma_{ik} = -p\delta_{ik}. \quad (2.6)$$

Its non-zero components are simply equal to the pressure.

In the general case of an arbitrary deformation, the non-diagonal components of the stress tensor are also non-zero. This means that not only a normal force but also tangential (shearing) stresses act on each surface element. These latter stresses tend to move the surface elements relative to each other.

In equilibrium the internal stresses in every volume element must balance, i.e. we must have F, = 0. Thus the equations of equilibrium for a deformed body are

$$\partial \sigma_{ik}/\partial x_k = 0. \quad (2.7)$$

If the body is in a gravitational field, the sum F + *pg* of the internal stresses and the force of gravity (pg per unit volume) must vanish; ρ is the density! and g the gravitational acceleration vector, directed vertically downwards. In this case the equations of equilibrium are

| $\partial \sigma_{ik}/\partial x_k + \rho g_i = 0.$ | (2.8) |
|-----------------------------------------------------|-------|
|-----------------------------------------------------|-------|

The external forces applied to the surface of the body (which are the usual cause of deformation) appear in the boundary conditions on the equations of equilibrium. Let Ρ be the external force on unit area of the surface of the body, so that a force Ρ *df* acts on a surface element *df.* In equilibrium, this must be balanced by the force *—aikdfk* of the internal stresses acting on that element. Thus we must have *Pidf—aikdfk —* 0. Writing *dfk = nkdf* where η is a unit vector along the outward normal to the surface, we find

$$\sigma_{ik}n_k = P_i. \quad (2.9)$$

This is the condition which must be satisfied at every point on the surface of a body in equilibrium.

We shall derive also a formula giving the mean value of the stress tensor in a deformed body. To do so, we multiply equation (2.7) by *xk* and integrate over the whole volume:

t Strictly speaking, the density of a body changes when it is deformed. An allowance for this change, however, involves higher-order quantities in the case of small deformations, and is therefore unimportant.

integral, we find \$P,xk *df* = *\aik d V = Vaiki* where *V* is the volume of the body and *dik* the mean value of the stress tensor. Since *aik = akh* this formula can be written in the symmetrical form

$$\bar{\sigma}_{ik} = (1/2V) \int \phi(P_i x_k + P_k x_i) df. \quad (2.10)$$

Thus the mean value of the stress tensor can be found immediately from the external forces acting on the body, without solving the equations of equilibrium.

Let us now go back to the proof given above that the stress tensor is symmetrical, since it is in need of refinement. The physical condition imposed, that the tensor *Mik* be representable as an integral over the surface alone, is satisfied not only if the antisymmetrical part of the tensor *aik* (that is, the integrand in the volume integral in (2.3)) is zero, but also if it is a divergence, i.e. if

$$\sigma_{ik} - \sigma_{ki} = 2\partial \phi_{ik}/\partial x_i, \quad \phi_{ikl} = -\phi_{kil}, \quad (2.11)$$

where φΜ is any tensor antisymmetrical in the first pair of suffixes. In the present case, this tensor is to be expressed in terms of the derivatives *dujdx^* and accordingly the stress tensor contains terms in higher derivatives of the displacement vector. Within the theory of elasticity as described here, all such terms should be regarded as higher-order small quantities and omitted.

It is, however, important in principle that the stress tensor can be reduced to a symmetrical form even if these terms are not neglected.f The reason is that the definition (2.1) of this tensor is not unique: any transformation is possible that is of the form

$$\bar{\sigma}_{ik} - \sigma_{ik} = \partial_{\chi_{ikl}} / \partial \chi_l, \quad \chi_{ikl} = -\chi_{iik}, \quad (2.12)$$

where χΜ is any tensor antisymmetrical in the last pair of suffixes. Evidently, the derivatives *dcik/dxk* and *ddik/dxk,* which determine the force F, are identically equal. If the antisymmetrical part of *aik* has the form (2.11), then an unsymmetrical *aik* can be made symmetrical by a transformation of this type. The symmetrical tensor is

$$\bar{\sigma}_{ik} = \frac{1}{2}(\sigma_{ik} + \sigma_{ki}) + \partial(\phi_{iik} + \phi_{kii})/\partial x_i; \quad (2.13)$$

it is easy to see that *dik - aik* has the form (2.12) with

$$\chi_{ikl} = \phi_{kli} + \phi_{ilk} - \phi_{ikl} \quad (2.14)$$

(P. C. Martin, O. Parodi and P. S. Pershan 1972).

## §3. The thermodynamics of deformation

Let us consider some deformed body, and suppose that the deformation is changed in such a way that the displacement vector u, changes by a small amount <5u,; and let us determine the work done by the internal stresses in this change. Multiplying the force *F.* = *daik/dxk* by the displacement <5u, and integrating over the volume of the body, we have *\$OR dV* = *\(daikldxk)6ui dV>* where *SR* denotes the work done by the internal stresses per unit volume. We integrate by parts, obtaining

$$\int \delta R \, dV = \oint \sigma_{ik} \delta u_i \, df_k - \int \sigma_{ik} \frac{\partial \delta u_i}{\partial x_k} \, dV.$$

t In accordance with the general results of the microscopic theory *{Fields,* §32).

By considering an infinite medium which is not deformed at infinity, we make the surface of integration in the first integral tend to infinity; then *aik* = 0 on the surface, and the integral is zero. The second integral can, by virtue of the symmetry of the tensor *aik,* be written

$$\begin{aligned} \int \delta R \, dV &= -\frac{1}{2} \int \sigma_{ik} \left( \frac{\partial \delta u_i}{\partial x_k} + \frac{\partial \delta u_k}{\partial x_i} \right) dV \\ &= -\frac{1}{2} \int \sigma_{ik} \delta \left( \frac{\partial u_i}{\partial x_k} + \frac{\partial u_k}{\partial x_i} \right) dV \\ &= - \int \sigma_{ik} \delta u_{ik} \, dV. \end{aligned}$$

Thus we find

$$\delta R = -\sigma_{ik} \delta u_{ik}. \quad (3.1)$$

This formula gives the work *dR* in terms of the change in the strain tensor.

If the deformation of the body is fairly small, it returns to its original undeformed state when the external forces causing the deformation cease to act. Such deformations are said to be *elastic.* For large deformations, the removal of the external forces does not result in the total disappearance of the deformation; a *residual deformation* remains, so that the state of the body is not that which existed before the forces were applied. Such deformations are said to be *plastic.* In what follows (except in Chapter IV) we shall consider only elastic deformations.

We shall also suppose that the process of deformation occurs so slowly that thermodynamic equilibrium is established in the body at every instant, in accordance with the external conditions. This assumption is almost always justified in practice. The process will then be thermodynamically reversible.

In what follows we shall take all such thermodynamic quantities as the entropy S, the internal energy *S,* etc., relative to unit volume of the body, and not relative to unit mass as in fluid mechanics, and denote them by the corresponding capital letters.

The following remark should be made here. Strictly speaking, the unit volumes before and after the deformation should be distinguished, since they in general contain different amounts of matter. We shall always (except in Chapter VI) relate the thermodynamic quantities to unit volume of the undeformed body, i.e. to the amount of matter therein, which may occupy a different volume after the deformation. Accordingly, the total energy of the body, for example, is obtained by integrating *S* over the volume of the undeformed body.

An infinitesimal change *dS* in the internal energy is equal to the difference between the heat acquired by the unit volume considered and the work *dR* done by the internal stresses. The amount of heat is, for a reversible process, *TdS,* where Τ is the temperature. Thus *dS* = rdS-dR ; with *dR* given by (3.1), we obtain

$$d\mathcal{E} = TdS + \sigma_{ik} du_{ik}. \quad (3.2)$$

This is the fundamental thermodynamic relation for deformed bodies.

In hydrostatic compression, the stress tensor is *aik = — pSik* (2.6). Then *cikduik =* 

*-pSikduik = -pduu.* We have seen, however (cf. (1.6)), that the sum u" is the relative volume change due to the deformation. If we consider unit volume, therefore, *uu* is simply the change in that volume, and du u is the volume element d *V.* The thermodynamic relation then takes its usual form

**d 
$$\mathcal{E} = TdS - pdV$$
.** (3.2a)

## §4. Hooke's law

In order to be able to apply the general formulae of thermodynamics to any particular case, we must know the free energy F of the body as a function of the strain tensor. This expression is easily obtained by using the fact that the deformation is small and expanding the free energy in powers of *uik.* We shall at present consider only isotropic bodies. The corresponding results for crystals will be obtained in §10.

In considering a deformed body at some temperature (constant throughout the body), we shall take the undeformed state to be the state of the body in the absence of external forces and at the same temperature; this last condition is necessary on account of the thermal expansion (see §6). Then, for *uik =* 0, the internal stresses are zero also, i.e. *aik* = 0. Since *aik = dF/duik,* it follows that there is no linear term in the expansion of F in powers of *uik.* 

Next, since the free energy is a scalar, each term in the expansion of F must be a scalar also. Two independent scalars of the second degree can be formed from the components of the symmetrical tensor *uik:* they can be taken as the squared sum of the diagonal components (u,,2 ) and the sum of the squares of all the components *(uik ).* Expanding F in powers of ulfc, we therefore have as far as terms of the second order

$$F = F_0 + \frac{1}{2}\lambda u_{ii}^2 + \mu u_{ik}^2. \quad (4.1)$$

This is the general expression for the free energy of a deformed isotropic body. The quantities λ and *µ* are called *Lama coefficients.* 

We have seen in §1 that the change in volume in the deformation is given by the sum *uu.*  If this sum is zero, then the volume of the body is unchanged by the deformation, only its shape being altered. Such a deformation is called a *pure shear.* 

Introducing the (Helmholtz) free energy of the body, F = *S—* Γ5, we find the form

$$dF = -SdT + \sigma_{ik} du_k \quad (3.3)$$

of the relation (3.2). Finally, the thermodynamic potential (Gibbs free energy) Φ is defined as

$$\Phi = \mathcal{E} - TS - \sigma_{ik} u_k = F - \sigma_{ik} u_k. \quad (3.4)$$

This is a generalization of the usual expression Φ = *& — TS + pV.f* Substituting (3.4) in (3.3), we find

$$\Phi = -SdT - u_{ik} d\sigma_{ik}. \quad (3.5)$$

The independent variables in (3.2) and (3.3) are respectively *S, uik* and *T, uik.* The components of the stress tensor can be obtained by differentiating \$ or F with respect to the components of the strain tensor, for constant entropy 5 or temperature Γ respectively:

$$\sigma_{ik} = (\partial \boldsymbol{\theta} / \partial u_{ik})_S = (\partial F / \partial u_{ik})_T. \quad (3.6)$$

Similarly, by differentiating Φ with respect to the components *aik,* we can obtain the components *uik:* 

$$u_{ik} = -(\partial\Phi/\partial\sigma_{ik})_T. \quad (3.7)$$

f For hydrostatic compression, the expression (3.4) becomes Φ = *F* + pu" = *F* + *p( V — V0\* where *V - V0* is the volume change resulting from the deformation. Hence we see that the definition of Φ used here differs by a term - ρ *V0* from the usual definition Φ = *F +* ρ *V.*