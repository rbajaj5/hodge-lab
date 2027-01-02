# Pure weight zero and the three coordinate hyperplanes

For Coupled Klein, write the octic denominator class as $`D=w(G)`$ in the cubic field parametrization of the [previous calculation](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21006800), with $`G=7F`$. A pure weight-zero solution requires

$$
w(Y_j)\notin (Y_j)\quad\text{for at least one } j\in\{0,1,2\}.
$$

Indeed the calculation below excludes the entire 33-dimensional space tangent to all three $`Y_j=0`$ simultaneously. Adding a quadratic multiple of the Euler field preserves this condition. It concerns the **parameter field**, with all Koszul corrections of the required weight allowed in the numerator. The unrestricted weight has 45 coordinates. The conclusion concerns global divisibility, with no transversality claim at individual points.

## Proof by projection

In the gauge removing $`Y_0`$-divisible terms from its own component, the tangent subspace has six groups of five diagonal fields. For each quadratic monomial $`m`$ in the three $`Y`$ variables take $`m Z\partial_Z`$ for $`Z=X_0,X_1,X_2,Y_1,Y_2`$. There are also three off-diagonal fields with coefficients $`a,b,c`$ in the following order.

$$
X_1^2X_2\partial_{X_0},\qquad X_0X_2^2\partial_{X_1},\qquad X_0^2X_1\partial_{X_2}.
$$

At every stage use `project` from `octic.py` on the active coordinates. This eliminates the columns of multiples of $`G`$ and products with a Koszul parameter by rational column operations. To extract equations on a set of monomials, move the unwanted columns first. Row-reduce the resulting quadrics over the rationals and keep rows zero in every unwanted column. The span tests below reduce the resulting integer rows modulo 1009 only after that elimination. Full span lifts by a nonzero minor.

1. With 33 coordinates, 86 independent quadrics give five supported on the $`Y_1^2`$ group alone and five on the $`Y_2^2`$ group alone. For each, quartic multiples span all 210 sextics on five variables. Both groups vanish, leaving 23 coordinates.
2. If any one of $`a,b,c`$ is zero, reproject with it omitted. In each case the resulting quadrics span all three degree-two monomials on the other two, forcing both to vanish.
3. Suppose all three are nonzero. For each in turn, extract the quadrics entirely divisible by it, then divide. Together these give eight independent linear equations, forcing all five $`Y_0^2`$ entries to vanish. Reproject on the remaining 18 coordinates and repeat the division. These nine linear equations, multiplied by all active variables and taken together with the projected quadrics, imply $`a^2=0`$ over the rationals. This contradicts the branch hypothesis.
4. We are left with 20 diagonal entries. The $`Y_0Y_1`$ group gives five quadrics whose quartic multiples span all 210 sextics. The $`Y_0Y_2`$ group gives six quadrics whose quadratic multiples span all 70 quartics.
5. The ten entries in the $`Y_0^2`$ and $`Y_1Y_2`$ groups remain. Use `cubic` on those ten, multiplying the original bracket by each coefficient and identifying equal products of two field coordinates and one Koszul parameter across the blocks. The rational nuisance rank is 8,933. After projection, the cubics have rank 169 modulo 1009 and their linear multiples span all 715 quartics. Hence all entries vanish.

## Limits and replay

An exploratory unrestricted projection outside the replay scripts had nuisance rank 1,361 and 74 independent quadrics. A pilot full rational row reduction took about 50 seconds and printing very large coefficients exceeded Python’s integer conversion limit. Testing the five-coordinate square groups directly in the unrestricted modular projection did not isolate a useful block. The 12 excluded coordinates in the tangent hypothesis are precisely the coefficients of cubic monomials in two $`Y`$ variables in the component for the third. We have no argument for dropping those coordinates in general.

With the same input and dependencies as `octic.py` run the following from this directory. Keep `octic.py` alongside the script or in the earlier notebook location.

~~~text
python -B -X utf8 zero.py reduce
python -B -X utf8 zero.py finish
~~~

Compare the parsed outputs with [the reduction](zero-reduce.json) and [the ten-coordinate check](zero-finish.json). The final indices in the first file must match the initial indices in the second. The finite calculations do not address mixed weights or give a verified sextic solution.

## One extra coordinate

Retain all 33 tangent coordinates, and allow exactly one of the twelve additional coordinates to be nonzero. For $`Y_j^2 Y_k\partial_{Y_i}`$ with distinct indices, the [six rational projections](single.py) each isolate the square of that coefficient. Its column adds one rank in each [matrix](single.json), forcing the coefficient to be zero.

For $`Y_j^3\partial_{Y_i}`$, $`i\ne j`$, suppose that coefficient is nonzero. [Reproject](cubes.py) after each deletion. Extract rows supported on products divisible by the assumed nonzero coordinate and divide by it to get linear equations. Separately extract rows supported on squares. A singleton in either echelon form forces the corresponding coordinate to vanish. In [all six cases](cubes.json) the three off-diagonal $`X`$ coordinates (indices 6, 7, 14) vanish within three rounds. A pilot with only the linear tests stalled in five cases. The final calculation leaves 30 diagonal entries and one cube on each branch. It gives no existence claim. Run `single.py` and `cubes.py` as specified in [the overview](README.md).
