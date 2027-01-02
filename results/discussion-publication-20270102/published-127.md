**A product surface rules out a family of two-parameter moving lines.** For `one-reflection-skew`, take the marking chart $a=1$ of [Benjamin Diamond’s December draft](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671). Assuming Proposition 1.1, Theorem 1.2, (1.6) and Theorem 2.3 there, none of the points cut out on $`E:y^2=x^3+1`$ by

$$
y=bx+c^n,\qquad n\in\mathbb Z,\quad n\ge 2
$$

can give the required nonzero projected trace. The slope and intercept are algebraically independent. The key is to restrict the **adjoint two-forms** before testing the trace at a point.

**1. Restrict to the sheet $`b=r=0`$.** There $`P(t)=(1+c^6)t^3+1+\lambda^6`$. The derivative in $r$ of $`2PP''-(P')^2`$ at zero is $`12(1+c^6)(1+\lambda^6)`$. On this sheet $H=s$, and the marking surface is birational to the product

$$
\alpha^3=1+c^6,\qquad H^2=1+\lambda^6.
$$

The specialized line cuts out $`x^3=c^{2n}-1`$. Thus on this sheet splitting the cubic only requires a cover of the first curve, since the other roots differ by cube roots of unity. Each component is dominated by a product of curves. By Diamond’s Theorem 2.3 the motivated adjoints $`J_i`$ in (1.6), composed with restriction to a smooth model of such a component, vanish. In particular their holomorphic two-forms restrict to zero.

**2. Test the normal direction.** At $c=0$ and generic $`\lambda`$, the three roots $`x_i^3=-1`$ are distinct. Both covers are étale here, so we can keep this open unchanged on resolution. We have $`dy_i=x_i\,db`$ and hence

$$
Q_i^*\omega=\frac{dy_i}{3x_i^2}=\frac{db}{3x_i}.
$$

Each $`J_i(v)`$ has zero tangential part along $b=0$, so every wedge in (1.6) vanishes at this point. Yet as $v$ varies, success would recover $`\beta=H\,db\wedge dc\wedge d\lambda/(\alpha^2s^2)`$, which is nonzero there. This gives the contradiction even though the normal derivative of the slope is 1.

Adding $b$ times regular functions to either line coefficient near this sheet and test point preserves the argument. Only the normal derivatives can change. For $n=1$ the tangential derivative survives, so this argument stops. These are lines cutting triples on $E$, distinct from the [line rulings in projective four-space](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964). No general exclusion or solve follows.

This applies the [Diamond–Burns moving-point criterion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20635659) and [Ben Burns’ marking calculations](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20497365). Prepared for `rbajaj5` with OpenAI Codex for mathematical review. No Lean verification.
