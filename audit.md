# Checks and scope

## Literature and question

We checked the projected Gram convention against Seron et al. and Pioge et al. Conjugating every polarization accommodates a transpose convention. We verified the statement of Corollary 6.1 of the anonymous fixed-rank candidate directly in the November 2026 PDF. It already identifies the base and a conjugate construction. We checked the reciprocal d_n convention in Etayo, Hedenmalm and Ortega-Cerdà at (2.1.5), and compared the spherical log mean and charge with (2.1.7). We found no resolution of this prefactor comparison in the work screened. Searches can miss results.

Physics Commons PC-90109 and related checks for small photon numbers concern the first possible enhancement. Problem 20 concerns real rank-two data and different permanent inequalities. The present question fixes two complex dimensions for both output directions and polarizations and asks for a large-number coefficient.

## Proof checks

- The two-dimensional overlap is uniform in squared modulus. This sets the exponential in the denominator. Gram lengths cancel even for very unequal positive lengths. Zero columns are excluded because the event would then have probability zero.
- The mixed direction inequality covers singular covariance. When a ratio is competitive the maximizing covariance is eventually nonsingular, giving an integrated angular deficit bound. Uniform convergence of a smooth upper bound avoids taking derivatives of the singular log at poor polarization matches. The center of this upper bound can move with photon number.
- Contraction controls expected integrated square. Recovering log means also requires uniform local approximation in random mean square and independent Gaussian smoothing before shrinking the noise. In the core estimates the projection kernel is integrated in absolute value on the entire omitted region. Stationarity is imposed on intensity alone.
- An independent derivation checked the sphere density, torus phases and zero count. Discrete periodized projections for k=1,2,3,6 had traces within 1e-11 of k and idempotence errors below 1e-11. These floating checks supplement the kernel proof.
- For a square cell the parity sign in the Fourier kernel comes from a half-period displacement. Dropping it would change even the single-factor shape. Section 11 bounds the error after multiplying factors and integrates the truncated product exactly.

## Numerical controls

- Two exact algorithms agree on optical configurations at six and twelve photons and on parallel and orthogonal controls. Raw integer ray lengths contribute one residual product of squared lengths to the denominator when unnormalized columns are doubled in the tensor product.
- The real-ball controls include one- and two-zero descriptions of the square lattice, translations by rational shifts, and near-triangular examples with up to 56 zeros. Nineteen malformed or nonwinning trials were rejected. No successful counterexample is known to us.
- Direct holomorphic sums use a different grid and a separate formula for the geometric mean. Angular integration recovers the real, imaginary and mixed peak curvatures. Nine local starts per k from 2 to 12 were tried. The best trial found at each k was rounded and re-evaluated by intervals.
- Only a successful strict inequality provides a disproof using the reduction. The checker does not certify the analytic reduction, existence of limits or universal optimality.
