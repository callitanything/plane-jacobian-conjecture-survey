# Methods and their limits

[Survey](../README.md) · [Notation](../guides/README.md) · [Cases](../cases/README.md) · [Sources](../sources/README.md)

## By subject

* [Statements and existence](#statements-and-existence)
* [Polynomials on the plane](#polynomials-on-the-plane)
* [Collisions and finite maps](#collisions-and-finite-maps)
* [Curves and infinity](#curves-and-infinity)
* [Elliptic curves and cubic equations](#elliptic-curves-and-cubic-equations)
* [Global analysis](#global-analysis)
* [Arithmetic and change of characteristic](#arithmetic-and-change-of-characteristic)
* [Operators and moments](#operators-and-moments)
* [Inversion and tensors](#inversion-and-tensors)

## Statements and existence

The choice of dimension, degree bound and field changes the space in which a counterexample must live. The space of maps, the equations for a collision and a certificate of impossibility answer different questions.

* [What would settle the plane problem?](foundations/scope.md) Equivalent endpoints, field and dimension, the three-variable example and its [exact check](../tools/check_collision.py).
* [How large is the space of plane Keller maps?](foundations/parameters.md) Upper and lower dimension bounds for the noninvertible locus, what a better bound would mean, why normalization changes the answer, and what density means.
* [What would establish existence without writing down a map?](foundations/existence.md) Certificate degrees, two extensions of one Laurent curve, finite coefficient algebras, descent and a mate for a test polynomial.

## Polynomials on the plane

Track what is fixed. An edge can determine the beginning of a formal solution. A given component determines the equation for a mate. Global polynomiality is a separate test.

* [What exactly is symmetric?](polynomials/symmetry.md) A line test, two classes of involutions, the smooth part of a quotient and a rational reflection.
* [Invariant curves and endomorphisms of complements](polynomials/complements.md) A backward image condition, an étale surjection of degree seven contradicting a complement assertion, and a power map that misses a line for even exponent.
* [Weighted edges, approximate roots and coefficient tests](polynomials/newton.md) A reduction to rectangles, one or two Laurent expansions, and the difference between a grading and a leading form.
* [Three weights in one component](polynomials/sparse.md) A single line handles four support exclusions. A separate argument treats both axis degrees large and compares the counting condition with mass in the Weyl algebra.
* [Two weighted homogeneous generators](polynomials/homogeneous.md) A trace on a field of Laurent coefficients and a construction equivalent to the cyclic equation.
* [Recovering the plane from weighted parts](polynomials/arcs.md) When a proper field lowers the degree, and when a rational cyclic action survives. A two-chart extension problem links this to a map from a surface.
* [What does a resultant measure?](polynomials/resultants.md) Two levels or one slice, the first moving Puiseux coefficient and an equality that would produce a counterexample.
* [Pairs over a coefficient curve](polynomials/base.md) Local charts, a realization criterion by ramification and a differential that detects missing charts.
* [Elementary rows and Jordan blocks at infinity](polynomials/rows.md) A test for one unimodular row, its relation to Smith factors and graded complete intersections and the extra restriction on gradients.
* [Fractional powers, flows and interpolation on a line](polynomials/variation.md) Integrable hierarchies and extension to the whole plane, a multiplication matrix and the first Moyal correction.
* [Relative differentials and polynomial mates](polynomials/exactness.md) Exactness, removal of poles, torsion and a comparison with prescribed genus.
* [How large a mate must one search for?](polynomials/primitives.md) Bounded linear systems, integration in a function field, and explicit degree and denominator bounds for a fixed Hamiltonian.
* [One path through a moving plane curve](polynomials/paths.md) Which deformations of the endpoints give every period, the integral lattice for simultaneous paths and a test for finite poles.
* [Independent formal primitives at finite exceptional values](polynomials/local.md) Local solutions, periods on shrinking paths and the exact contribution to the denominator from one point at infinity.
* [Boundary charts and the symmetries of a single component](polynomials/normalized.md) The local holomorphic equations needed on the normalized graph, a cyclic action at multiplicity two and a contrasting cubic example.
* [The first pole that can survive specialization](polynomials/deformation.md) Two orders force a polynomial mate. The third gives a collision at every precision, with an [exact check](../tools/check_cusp.py).
* [When a formal correction exists](polynomials/correction.md) A sharp criterion on a smooth surface, a change of inputs and a cubic construction.
* [A cyclic component and the next term on an arc](polynomials/cyclic.md) Averaging across a pole, two leading coefficient tests and a residue theorem for movable roots.

## Collisions and finite maps

A second point in a fiber, a missing sheet in a finite normalization and a kernel of multiplication each detect a different failure. Check which conditions certify finiteness over the original plane.

* [When can two inputs have the same image?](finite-maps/collisions.md) Matrices on a line, Bézoutians, a distinguished pair and the geometry of all displacements.
* [Finite normalization, monodromy and intermediate fields](finite-maps/covers.md) The retained primes, Galois symmetry and the canonical class of each intermediate surface.
* [Which coordinate descends to an intermediate field?](finite-maps/subfields.md) Three descent tests, irreducibility versus genus zero, and the difference between two degree bounds.
* [Two pullbacks of area and a trivial field intersection](finite-maps/intersection.md) Two successive coefficients exclude every rational expression in the corrected outputs. Integral fibers would change the test.
* [A cubic correction and a finite map of degree six](finite-maps/sextic.md) Why a rational change of either inputs or outputs fails for the two explicit corrections.
* [A pullback with the same monodromy for every Keller pair](finite-maps/monodromy.md) One elliptic curve and one isolated sign change, and the meaning of degree twelve.
* [Rational pullbacks and unramified boundary curves](finite-maps/pullbacks.md) A criterion for polynomiality with constant determinant, the full wreath product and indecomposable polynomial maps with rational symmetries.
* [Differential operators and the class of the diagonal](finite-maps/diagonal.md) A test for injectivity using curvature, a twisted determinant and the role of flatness over two commuting derivatives.
* [Trace forms, derivatives and the degree of a determinant](finite-maps/trace.md) A functional on the source, a lower bound at every matrix size and the exact obstruction to iterating a derivative.
* [Étale maps between the plane and other surfaces](finite-maps/surfaces.md) Étale surjections onto Danielewski surfaces, degree bounds with and without equivariance, maps to the affine quadric and the problem of mapping back.
* [Composing Keller maps](finite-maps/composition.md) The nonproper values of a composite, ordered uniqueness of prime factorizations, finite symmetry and what stabilizes along a tower.
* [Which open subsets are affine planes?](finite-maps/planes.md) Counting all charts without fixing a projection and testing restriction of an étale endomorphism.
* [From a pseudo-plane back to the plane](finite-maps/quotient.md) Which maps factor through a cover, the character of the action and two integral tests on different intervals.
* [One reduced inverse image and a surjection of fundamental groups](finite-maps/reduced.md) A criterion equivalent to the plane conjecture, even allowing contracted curves.
* [Replacing a dominant map from the plane by an étale map](finite-maps/domination.md) Where the minimum multiplicity in a fiber enters. Compare the greatest common divisor and the maximum.
* [Counting moved sheets at singular points](finite-maps/support.md) A local correction gives the Picard rank of the étale locus and separates two existence questions.
* [Fibrations by affine lines and a nowhere vanishing two-form](finite-maps/lines.md) A boundary number for each fiber, the resulting bound for singular fibers and the extra restriction from exactness.

## Curves and infinity

The branch curve of a finite germ, a curve of nonproper values and the missing divisors of a normalization are different objects. On fibers, distinguish a fixed direction from a general pencil and the input plane from an intermediate field.

* [Nonproper values and the boundary at infinity](curves/boundary.md) Local multiplicities, a common leading term, an index-one example and the conditions for realizing a boundary tree.
* [Transporting loops from a curve to a disc at infinity](curves/transport.md) An exact sequence, a correction by Orevkov and a loop that moves one selected set of sheets.
* [Two radii for the inverse image of a disc](curves/thresholds.md) How an inverse branch, a resolution tree and a vertical critical value determine different counts.
* [One pole, simple ramification and the full symmetric group](curves/onepole.md) A family separating distances in the base from the first meeting of points upstairs.
* [Which curves can contain the branch locus?](curves/stabilizers.md) A primitive character, an intermediate cover and an obstruction from the stabilizer.
* [Can a change of coordinates create a counterexample in the limit?](curves/specialization.md) An action extracted from a pole, specialization of covers and a contact estimate by dynamics.
* [Valuations at infinity and degree growth](curves/growth.md) How valuations compare the two dynamical degrees of a Keller map, with a Hénon map computed by hand and an étale map on another surface.
* [Neighborhoods of the line at infinity and flatness](curves/neighborhoods.md) A normal form and an obstruction to flatness, a conic example, two noninjective immersions and extension over the finite plane.
* [Degrees of images of lines](curves/images.md) The pullback of a line image, a finite and an infinite contribution for composites, double points under Keller maps and degree bounds for tangent equations.
* [From a cusp to a coefficient curve](curves/germs.md) Three ways to count local data, simultaneous extension at simple critical points and a finite list of covers.
* [The inverse image of a general line](curves/generic.md) Mori's rank formula, the integral correspondence ring and geometric units after separating the boundary.
* [Fibers, pencils and the genus of an intermediate curve](curves/fibers.md) Which component may be fixed, and where all fibers or all directions enter.
* [Constant units on a cyclic cover](curves/roots.md) Ford's conjecture in characteristic zero, the logarithmic approach and a verification in two variables.
* [Fields of definition of units and étale functions](curves/units.md) A restriction on normal closures and two sharp degrees of definition in a family with no rational mate.
* [A fixed component and intermediate curves of genus zero](curves/genus.md) Rotating branch values, gluing a surface and ruling out one or two poles by polynomiality on the plane.
* [Missing characters on the generic curve](curves/characters.md) A sufficient condition for a mate, the unit obstruction and the limits of one-dimensional characters.
* [What the poles say about a holomorphic differential](curves/differentials.md) Adjunction on a fixed fiber, an area estimate, and the leading coefficient from the period ratio in genus one.
* [A genus bound that would produce a polynomial mate](curves/gonality.md) Two genus comparisons and an omitted value on a gonal map. A critical polynomial attains equality.
* [A genus bound on every translate](curves/translations.md) Several disjoint discs in one graph force ramification on every intermediate cover.
* [Can one pencil realize the gonality on a family?](curves/pencils.md) Output changes make every pencil of bounded genus expensive, even for a finite map.
* [When can a pencil split after pullback?](curves/splitting.md) Repeated components, multiple fibers and restrictions at a finite base point give different counts.
* [How many sheets can a given genus support?](curves/degree.md) A degree bound from rotation, the conic pencil and a count of blowups in its fibers.
* [Can the adjoint map have a curve as its image?](curves/conics.md) Two directions of a conic pencil, the affine complement and two bases for a single cubic.
* [How much of a function on a fiber comes from the plane?](curves/restriction.md) Matching two pole filtrations by residues and a connectedness argument, with the exact endpoint.
* [When do equal pole orders give a ruled surface?](curves/ruling.md) Smoothness at the chosen point, the quadratic base change and simultaneous bounds on exceptional and ramification curves.
* [An open plane and a change of ruling](curves/changing.md) Two determinant comparisons, the multiplicity of a missing curve and a test for exceptional poles.
* [Beyond the Davenport equation](curves/lower.md) Three matching coefficients, simple real roots in a complex problem and a fourth coefficient that must have a rational primitive.
* [A matrix calculation for an entire family of rulings](curves/elimination.md) Two differential equations, a value and a derivative and a minor nonzero at every integer parameter in range.
* [Excess over a branch and contact with the discriminant](curves/excess.md) An inequality for each residual branch and a case where the sign of the total contact already follows from local degrees.
* [A curve must approach a branch value](curves/approach.md) Why the signed sum over the ends of every input curve is positive. An explicit constant also when the intermediate curve becomes fixed.

## Elliptic curves and cubic equations

The first group follows one long argument. The calculations also test constructions, including examples with smooth fibers and no polynomial mate. Use the [guide to the genus argument](../guides/genus-one.md) to see which reductions a particular exclusion needs.

* [Elliptic fibers on two affine planes](elliptic/models.md) Removing critical points by two rational substitutions and tracking a determinant and its reciprocal on different planes.
* [Contact with a critical curve and repeated changes of plane](elliptic/contact.md) A bound on contact, a descent to polynomial generators and a construction meeting local conditions at five critical points to arbitrary finite order.
* [Jacobi polynomials and a prescribed Jacobian on a cubic](elliptic/weights.md) A residue class left open in a preprint, a uniform valuation bound and [exact coefficient tables](../tools/check_weights.py) for one and several changes of plane.
* [Shears on a surface and descent of degree on the plane](elliptic/descent.md) Two changes of coordinates, a contact inequality, the exceptional degree ratio and the reverse construction.
* [How far apart are the terms of a prescribed Jacobian?](elliptic/leading.md) A gap forced by every factor of the critical curve and tests that use the particular values of a proposed construction.
* [When the first local and global tests agree](elliptic/endpoints.md) A construction with four compatible weights and the obstruction from two more, including both endpoints of a valuation interval.
* [Common zeros in different degrees](elliptic/common.md) A hypergeometric recurrence, squared differences on two intervals and an elliptic polynomial without critical points or a mate.
* [A final coefficient test for three poles](elliptic/dual.md) Alternating changes of chart determine corrections to the leading term. Weights six and ten then impose incompatible residues.
* [One pole of maximum order](elliptic/single.md) A cubic equation with two possible sections, a root count in two planes and a critical-point-free polynomial with no mate.
* [Ramification in shrinking discs](elliptic/discs.md) A lower bound for an iterated derivative forces the numerator down to two. A separate cubic construction introduces a parity obstruction.
* [Order four and the first even power](elliptic/rotation.md) Interpolation removes all affine critical points. The first even term obstructs a mate and also closes the case of two poles at rotation order four.
* [A quartic and a quadric](elliptic/quartic.md) A second change of coordinates handles a degree ratio of one half and leaves two possible four-pole divisors in the connected case.
* [Alternating degree descent on two surfaces](elliptic/charts.md) A preserved ring, an odd degree and a different plane on which one critical point can escape.
* [Three sections of a cubic and the modulus at infinity](elliptic/sections.md) Two cancellations exclude the last connected case. The same three sections can be avoided on a plane with no critical point.
* [Two nodes and the order of the modular invariant](elliptic/nodes.md) Compare the lattice of a rational elliptic surface with the direction of the input at a node. An example passes the pole order test but fails rational integration.
* [Counting functions near a node](elliptic/valuation.md) Use a valuation ideal at a singular point and the dimension of plane polynomials to force four poles.
* [Four poles and two polynomial factors](elliptic/four.md) The last genus-one exclusion for a fixed component, the role of a common factor, and a shorter application to three sections.

### A fixed elliptic target

Here a map from a curve to a prescribed cubic replaces the search for a genus-one intermediate curve. The genus of the source curve is unrestricted.

* [Recovering two polynomials from one cubic pencil](elliptic/elliptic.md) A classical period equation, a linear test and the fourth-order data at nodes.
* [Two groups of vanishing cycles and one differential equation](elliptic/wronskian.md) A singular value decomposition and two determinants convert local conditions into control of every period.
* [From integral periods to polynomial coordinates](elliptic/recovery.md) An integer from each of two branch values and a count of rational points that excludes all remaining poles.
* [One point missing from the boundary count](elliptic/cylinder.md) How adding a whole line lets one rational point lie over the origin in the affine plane.
* [Cyclic and alternating covers with the same deficit](elliptic/deficit.md) Two families passing both tests, and the symmetry that prevents a polynomial Keller composition.
* [Recovering polynomials on a second plane](elliptic/downstairs.md) A further test on one restriction and why invariance of the recovered pair follows from the pencil.
* [Four points on a line and two nodal curves](elliptic/chebyshev.md) A lower bound for moved letters on every odd Chebyshev pencil, in conflict with an upper bound from the plane.
* [Which integer multiples occur on the elliptic fibers?](elliptic/division.md) Local fixed letters, torsion curves with two ends and a polynomial map realizing doubling.

## Global analysis

Local inverse branches can be continued under specific hypotheses. The main questions are which paths can escape and when a family of local choices is single valued.

* [Global inversion from topology, flows and analysis](analysis/analytic.md) Which inverse curves, which operator, which center and which approximation would suffice?
* [Lifting a coordinate disc from a product torus](analysis/corner.md) A compact component, avoidance of the whole corner and the difference between commuting meridians and disjoint sheets.
* [Can a local inverse be continued rationally along lines?](analysis/continuation.md) Two direct tests of an argument for a single-valued extension.
* [What iteration can detect on an escaping leaf](analysis/escape.md) A local form, one disc for all iterates, a global time and an abstract comparison surface.
* [Wreath products after a change of coordinates](analysis/iteration.md) A meridian supported in one block and the full monodromy of every iterate.
* [Sums over a time fiber](analysis/timesums.md) When the field trace controls cancellation in an infinite sum, and a partial fraction expansion for a single line.

## Arithmetic and change of characteristic

Changing the field introduces extra solutions. Some bounds survive reduction, others need uniform control before reduction, and lifting must preserve polynomiality.

* [Integral points, radii and the lost part of a fiber](arithmetic/arithmetic.md) A two-point criterion, a product formula and an extra zero that disappears under completion.
* [How far does an algebraic branch converge?](arithmetic/radius.md) Branch values versus resultant zeros, a loss at small primes, sharp examples and the product over all places.
* [A collision on a closed non-Archimedean bidisc](arithmetic/bidisc.md) An algebraic analytic example in every residue characteristic, the unit condition and a warning about counting roots.
* [Reduction modulo primes and the role of a degree bound](arithmetic/modular.md) A collision certificate, prime fields, a separable counterexample in every positive characteristic and strong Keller equations.
* [When the least degree depends on Frobenius](arithmetic/reductions.md) Solving modulo primes, assembling primitives over a number field and computing the degree from reducible fibers.
* [When a coefficient must survive](arithmetic/cartier.md) The limits of a support argument, the Cartier–Manin matrix and an explicit prime bound for a family of submersions.
* [How many coefficients detect exactness at a prime?](arithmetic/coefficients.md) A linear cutoff for a relative integral, the Cartier operator and the distinction between one prime and a set of density one.
* [Exact differentials at infinitely many primes](arithmetic/periods.md) An example of density one half, Gauss–Manin derivatives and a criterion from shrinking circles and invariant cycles.
* [Lifting a plane pair through powers of a prime](arithmetic/lifting.md) First and higher obstructions, two algebraic constructions, degree growth and an obstruction to rational changes.
* [How much does it cost to straighten a line?](arithmetic/straightening.md) An exact radius for one lift and a lower bound on the degree of a shear even for varying lifts.
* [Digit operators, traces and two multiplications](arithmetic/digits.md) Testing inversion and finiteness separately, what a carry changes, and [an exact check over two fields](../tools/check_digits.py).
* [Choosing inverse images definably](arithmetic/choice.md) When one formula can pick an inverse image over a valued field, which stabilizers of points and types occur, and when one curve detects several actions.

## Operators and moments

Vanishing, surjectivity and lifting depend on the operator, its domain and its coefficient ring. The following comparisons include known stronger conjectures.

* [Weyl algebras, Poisson brackets and the missing lift](operators/operators.md) Rank, matrix size, the graph condition and [two exact calculations](../tools/check_weyl.py).
* [Generalized Weyl algebras and the quadric cone](operators/weyl.md) Reduction modulo primes to one singular surface, lifting to the plane, and contracted curves as the remaining obstruction.
* [Kernels, slices and the plinth ideal](operators/kernels.md) The extra variable in the kernel conjecture, rational slices and iterates of a Lie derivative.
* [Moments, constant terms and images of operators](operators/moments.md) A criterion on the plane, strong vanishing principles, and the examples that distinguish them.

## Inversion and tensors

Which part of a polynomial map can be recovered from a matrix or tensor? Keep track of the number of variables when passing back from the transformed problem.

* [Inverse coefficients, trees and changes of dimension](inversion/inversion.md) A finite gap, two ideal tests, contractions on trees and what a quadratic reduction actually preserves.
* [Tensor geometry and the information lost by a contraction](inversion/tensors.md) The asymptotic spectrum, a conditional estimate for repeated character rows, common tensors at many primes and a test for decomposability.
* [What subtree shuffles and local tensor prices can detect](inversion/shuffling.md) A converse using triangular maps, a fixed path length where the test fails and [two examples that separate price from degree](../tools/check_trees.py).
* [Which matrix identities force a polynomial inverse?](inversion/matrices.md) A common flag, orders of nilpotence, row dependencies and the [reconstruction of a cubic collision](../tools/check_cubic.py).
* [Gradient maps and the number of variables](inversion/hessian.md) Doubling, a five-variable collision, partial Legendre transforms and two proposed converses in dimension four.
