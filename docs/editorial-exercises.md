# Editorial and mathematical review of the 24 reference exercises

The reference-exercises agent reviewed the statements, three hints and complete
solutions in D1, D2, I1 and I2 at baseline `9509912` and edited those four
manuscripts. All final answers were correct. The main revisions clarify
domain restrictions, distinguish objects with similar notation, make hints
more progressive and supply intermediate calculations where a reader could
lose a sign or factor.

As a separate check, a one-off SymPy 1.14 calculation differentiated the
13 original functions, took left and right difference-quotient limits at one
input per function, differentiated the indefinite answers on their respective
intervals and evaluated the definite integrals from their original integrands.
These supplemental checks are separate from the maintained numerical suite.
The source review included explicit domain reasoning, which simplification
alone can erase. This is an agent review. No human trial is claimed.

## Differentiation

| ID | Calculation and finding |
|---|---|
| D1-001 | The derivative $12x^2-10x+7$ gives $7$ at zero. The quotient check separates the constant term from the constant multiplier. |
| D1-002 | Both terms $5/(2\sqrt{x})+6/x^3$ are positive on the common domain $x>0$. At $4$ they sum to $43/32$. |
| D1-003 | Holding both parameters fixed gives $2ax+b$, hence $11$ at $(x,a,b)=(3,2,-1)$. A varying coefficient introduces an extra product-rule term. |
| D1-004 | Cancellation gives slope $1$ off $3$, checked at $4$. The missing value of the continuous extension is $6$. Step 6 bounds the increment to avoid the hole. |
| D1-005 | The quotient is $2x+h+2$ for nonzero $h$. At $-1$ the slope is zero. The new comparison at $0$ exposes the error of substituting first. |
| D1-006 | Termwise division gives slope $4x-4/x^2$ off zero, hence $7$ at $2$. The split quotient calculation shows how the reciprocal contributes $-1$. |
| D2-001 | Expansion confirms $24x(3x^2+1)^3$. In addition to the zero slope at zero, the new check gives $1536$ at $1$, sensitive to a lost factor. |
| D2-002 | Both product-rule terms appear explicitly. At $\pi$ the sine term vanishes and the cosine term gives $-\pi^2$. |
| D2-003 | Polynomial division gives derivative $1-2/(x-1)^2$, hence $-1$ at $2$. The first hint now tests cancellation because the original rates actually coincide at $1/2$. The pole at $1$ has opposite one-sided infinities. |
| D2-004 | The inner factor $4x$ times $\exp(2x^2-3)$ gives slope zero at the minimum. The graph is symmetric about the vertical axis. |
| D2-005 | The slope $2x/(1+x^2)$ equals $1$ at $1$. This input also disproves splitting the logarithm across addition. |
| D2-006 | Differentiating the squared relation gives $x/\sqrt{1+x^2}$. Division is safe even at $0$, where the slope is zero. |
| D2-007 | The slope $6(\sin(2x))^2\cos(2x)$ vanishes at $\pi/4$. The symmetry check uses $\delta$ for the increment so $h$ denotes only the sine function. |

## Integration

| ID | Calculation and finding |
|---|---|
| I1-001 | Differentiating $2x^3-2x^2+5x+C$ recovers the polynomial. The mean value theorem explains why one constant suffices on the real line. |
| I1-002 | The derivatives of $3\ln(x)$ for positive inputs and $3\ln(-x)$ for negative inputs both give $3/x$. The two constants are independent because no admissible interval crosses zero. |
| I1-003 | The endpoint difference $10-(-2)=12$ equals the area of the trapezoid above the axis. |
| I1-004 | The exponential is positive, so matching coefficients gives $3A=1$. Differentiating confirms $A=1/3$. |
| I1-005 | The primitive $2\sin(x)+3\cos(x)+C$ restores the negative sine term. Both minus signs in the integration now appear explicitly. |
| I1-006 | Signed contributions cancel to zero. Two areas of $1/2$ sum to $1$. Step 2 now identifies $x$ as the function changing sign. |
| I2-001 | The bounds $1,2$ give $(16-1)/4=15/4$. The direct substitution uses no division by the inner derivative at zero. |
| I2-002 | Differentiating $(1+x^2)^5/10$ gives $x(1+x^2)^4$ on the whole real line, including zero. |
| I2-003 | The cubic fixes both endpoints and gives $e-1$. The example $1/2\mapsto1/8$ illustrates what changes in the interior. |
| I2-004 | The argument of $\ln(2+\sin(x))$ lies in $[1,3]$. Differentiation recovers the integrand even at $\pi/2$, without an inverse branch. |
| I2-005 | The increasing substitution sends $1,0$ to $2,1$. The result $-\ln(2)$ has the expected sign for the reversed integral. |
