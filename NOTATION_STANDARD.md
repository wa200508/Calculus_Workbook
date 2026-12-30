# Notational conventions

Consider the height $z=f(x,y)$ of a surface. How fast does the height change
as $x$ increases? The answer depends on whether $y$ stays fixed or follows a
path. The notation in this chapter makes that choice explicit. The sources
for these conventions are listed in [the notation review](NOTATION_REVIEW.md).

## 1. Objects, domains, and dependencies

Derivatives are written as Leibniz operators followed by a parenthesized
expression. The operator names the differentiation variable; the expression
shows the function and its arguments. This makes a derivative readable without
having to recover an omitted dependency from an earlier paragraph.

A problem statement establishes four aspects of the calculation:

1. **Objects and types.** A quantity may be a scalar, a vector of a stated dimension, a matrix of a stated shape, or a tensor whose space, basis, and component indices have been specified.
2. **Dependencies.** Independent variables are distinguished from dependent quantities and fixed parameters. Intermediate functions are named when they make a long expression easier to follow.
3. **Domains and assumptions.** The admissible inputs and excluded values are stated, together with relevant sign or regularity conditions.
4. **Operations and outputs.** The variable of differentiation or integration is identified, as are the quantities held fixed and the type of the result.

The same information is repeated in a solution when it is needed to follow a
particular step. A vector or matrix can serve as one function argument once its
components and dependencies have been defined. This keeps the expressions
manageable while preserving the distinction between a scalar input and a
collection of inputs.

## 2. Delimiters and object typography

### Delimiters

| Notation | Meaning in this book | Associated convention |
|---|---|---|
| $f(x,y)$ | Function value at the listed inputs | Parentheses immediately following a function name enclose its arguments |
| $(a+b)$ | Grouping | The complete operand of a derivative is enclosed in parentheses |
| A displayed bracketed column or rectangular array | Vector or matrix representation | The object's type and shape are stated with the array |
| $[a,b]$ | Closed interval | Its scalar input satisfies $a\leq x\leq b$ |
| $\{x:x>0\}$ | Set | Braces delimit a set rather than an ordinary algebraic group |
| $A_{ij}(t)$, $T_{ijk}(t)$ | Scalar components | The parent object, basis, index ranges, and dependencies are specified locally |

Square brackets have several established meanings, including closed intervals
and array representations. They therefore do not, by themselves, identify a
tensor. In this book they are retained for arrays and closed intervals;
parentheses are used for derivative operands and algebraic grouping. Nested
groups are distinguished by parentheses of different sizes. Object type is
established by a definition rather than by delimiters alone.

### Object typography

| Object | Convention | Example declaration |
|---|---|---|
| Scalar | Ordinary italic | $x\in\mathbb R$: independent real scalar |
| Scalar-valued function | Ordinary mathematical type with explicit arguments | $z=f(x,y)\in\mathbb R$: dependent scalar output |
| Vector | Bold lowercase | $\mathbf r(t)\in\mathbb R^3$: column vector depending on scalar $t$ |
| Matrix | Bold uppercase | $\mathbf A(t)\in\mathbb R^{m\times n}$: matrix depending on scalar $t$ |
| Tensor of order three or higher | Bold calligraphic uppercase | $\boldsymbol{\mathcal T}(t)$: tensor with a specified space, order, basis, and component shape |

Scalar entries are denoted in ordinary type: $r_i(t)$, $A_{ij}(t)$, and
$T_{ijk}(t)$. Tensor order is distinguished from tensor rank, which has other
mathematical meanings. The typography in the table represents the convention
adopted for this book rather than a universal convention.

### Function arguments and fixed parameters

A function and a value of that function are distinct objects. The symbol $f$ denotes a function and $f(x,y)$ is its value at the displayed inputs.
Accordingly, a dependent scalar output is written as $z=f(x,y)$ rather than
$z=f$.

A semicolon can separate fixed parameters from variable inputs. For
example, in the real scalar function $f(x;a)=ax^2$, $x$ is an independent real
scalar input and $a$ is a fixed real scalar parameter. The semicolon records
this distinction; it does not denote an additional calculus operation.
When a quantity varies with an input, its dependence is displayed explicitly,
as in $a(x)$.

For a real scalar function $z=f(x,y)$ of two independent real scalar
coordinates, $x$ and $y$ vary independently. A dependence on a single path
parameter is represented instead by

$$
t\longmapsto (x(t),y(t))\longmapsto z(t)=f(x(t),y(t)).
$$

Here $t$ is the independent real scalar parameter; $x(t)$ and $y(t)$ are
dependent real scalar coordinates; and $z(t)$ is the dependent real scalar
output. The parenthesized coordinate pair represents a point and is
separate from the bracketed column-vector representation.

## 3. Derivatives

### One independent scalar variable

For a differentiable real scalar-valued function $f(x)$ of an independent
real scalar input $x$, the derivative is denoted by

$$
\frac{d}{dx}\left(f(x)\right).
$$

The operator $d/dx$ denotes differentiation with respect to $x$; the
parenthesized expression is its operand. The differentiation variable and
the function's input are therefore visible in the same expression. Prime
marks and time dots are replaced by this operator notation in worked
calculations. An additional pair of parentheses around the operator itself
is not part of the adopted convention.

The second derivative is represented by the established higher-order
operator, whose repeated-operation meaning is

$$
\frac{d^2}{dx^2}\left(f(x)\right)
=\frac{d}{dx}\left(\frac{d}{dx}\left(f(x)\right)\right).
$$

The superscript $2$ indicates two successive differentiations rather than
the square of the derivative. Intermediate derivatives are displayed in
worked higher-order calculations.

Evaluation of the derivative at a fixed real scalar input $a$ is denoted by

$$
\left.\frac{d}{dx}\left(f(x)\right)\right|_{x=a}.
$$

The vertical bar denotes evaluation of the differentiated expression.
Differentiation precedes substitution of the specified input. This
operation differs from differentiation of the constant value $f(a)$.

### Several independent scalar variables

For a differentiable real scalar function $f(x,y)$ of independent real
scalar inputs $x,y$, partial differentiation is written as

$$
\frac{\partial}{\partial x}\left(f(x,y)\right),
\qquad y\text{ held fixed}.
$$

The variable of differentiation is given in the denominator of the
operator. The other independent inputs and fixed parameters are identified
in accompanying text. Where different choices of fixed quantities lead to
different results, the held-fixed quantities are stated with each relevant
expression. A subscripted evaluation bar is reserved for evaluation and is
not also used to denote a held-fixed quantity.

The symbols $d$ and $\partial$ distinguish ordinary and partial
differentiation. In a partial derivative, one independent coordinate varies
while the others are held fixed. Ordinary differentiation applies to an
expression with one independent scalar input, including a composition
whose coordinates depend on a single path parameter.

For a differentiable real scalar function $f(x,y)$ and differentiable real
scalar paths $x(t),y(t)$ with independent real scalar parameter $t$, the
path derivative is represented by

$$
\begin{aligned}
\frac{d}{dt}\left(f(x(t),y(t))\right)
={}&\left.\frac{\partial}{\partial x}\left(f(x,y)\right)
\right|_{x=x(t),\,y=y(t)}
\frac{d}{dt}\left(x(t)\right)\\
&+\left.\frac{\partial}{\partial y}\left(f(x,y)\right)
\right|_{x=x(t),\,y=y(t)}
\frac{d}{dt}\left(y(t)\right).
\end{aligned}
$$

In the first partial derivative $y$ is held fixed; in the second $x$ is
held fixed. Each partial derivative is formed in the independent
coordinates, evaluated on the path, and multiplied by the corresponding
coordinate rate. The resulting path derivative is scalar-valued.

For example, consider the function $f(x,y)=xy^2$. With $y$ fixed, the
partial derivative with respect to $x$ is $y^2$. On the path $x(t)=t$,
$y(t)=t$, both coordinates change. The two terms above give $t^2+2t^2=3t^2$,
as expected from $f(t,t)=t^3$.

In a nested derivative the inner operator acts first. For this same function,

$$
\frac{\partial}{\partial y}\left(\frac{\partial}{\partial x}(f(x,y))\right)
=\frac{\partial}{\partial y}(y^2)=2y.
$$

Reversing the order gives the same result here. In general, equality requires
appropriate hypotheses, such as continuity of the second partial derivatives
on a neighborhood of the point.

### Vector and matrix outputs

For a single scalar input, differentiation of vector components is
performed in a fixed basis. For example, $t$ is an independent real scalar,
$\mathbf r(t)$ is a two-component real column vector, and $r_1(t),r_2(t)$
are differentiable real scalar component functions:

$$
\mathbf r(t)=\begin{bmatrix}r_1(t)\\r_2(t)\end{bmatrix},
\qquad
\frac{d}{dt}\left(\mathbf r(t)\right)
=\begin{bmatrix}
\frac{d}{dt}\left(r_1(t)\right)\\
\frac{d}{dt}\left(r_2(t)\right)
\end{bmatrix}.
$$

The derivative is a column vector with the same number of components.
Round derivative-operand delimiters are thereby distinguished from square
vector-display delimiters. Matrix and tensor derivatives are accompanied
by the corresponding shape declarations.

For a differentiable real vector-valued function
$\mathbf F(x_1,\ldots,x_n)\in\mathbb R^m$ of independent real scalar
coordinates $x_1,\ldots,x_n$, the Jacobian is an $m\times n$ matrix with
real scalar entries

$$
J_{ij}(x_1,\ldots,x_n)
=\frac{\partial}{\partial x_j}\left(F_i(x_1,\ldots,x_n)\right).
$$

The positive integers $m,n$ specify the output and input dimensions.
All coordinates $x_k$ with $k\ne j$ are held fixed. Index $i$ selects an
output, with $1\leq i\leq m$; index $j$ selects an input, with
$1\leq j\leq n$. Ellipses denote the general coordinate list; actual
coordinates are enumerated in concrete examples.

For a differentiable real scalar function $f(x,y)$ in ordinary Euclidean
coordinates, the gradient is the column vector

$$
\nabla f(x,y)=
\begin{bmatrix}
\frac{\partial}{\partial x}\left(f(x,y)\right)\\
\frac{\partial}{\partial y}\left(f(x,y)\right)
\end{bmatrix}.
$$

The other coordinate is held fixed in each entry. The scalar function's
Jacobian is the transpose of this gradient and is a one-row matrix. These
objects are distinguished by their defined shapes rather than denoted by
an ambiguous fraction with respect to a vector. The superscript
$\mathsf T$ denotes transpose.

### Matrix and tensor inputs

Derivatives with respect to matrix inputs are described first in terms of
individual scalar entries. For a real scalar function $\phi(\mathbf A)$ of
a real $m\times n$ matrix with independently variable entries, the matrix
gradient $\nabla_{\mathbf A}\phi(\mathbf A)$ has the same shape as
$\mathbf A$. Its $(i,j)$ entry is the scalar partial derivative with
respect to $A_{ij}$, with all other entries held fixed. For a symmetric or
otherwise constrained matrix, the independent parameters are identified
separately; all entries cannot then be regarded as independent inputs.

For a differentiable matrix-valued function $\mathbf F(\mathbf A)$, the
notation $\mathrm D\mathbf F(\mathbf A)(\mathbf H)$ denotes the derivative
at the matrix input $\mathbf A$, applied to the increment matrix
$\mathbf H$. The shapes of both matrices and of the output are specified
with the definition. This expression represents a linear map applied to
an increment rather than matrix division. Parentheses around the
increment argument are used in place of the square brackets found in
some references.

For tensor inputs and outputs, the tensor space, basis, component indices,
and index ranges are specified. In geometric tensor notation, upper and
lower indices have distinct meanings, which are defined with the objects.
Summations are written explicitly. Component differentiation is performed
in a fixed basis. A variation of the basis contributes additional terms.

### A symmetric increment

For a concrete example, let $\mathbf A$ be a real $2\times2$ matrix and set
$\phi(\mathbf A)=A_{12}^2+A_{21}^2$. With independent entries, the two
off-diagonal partial derivatives are $2A_{12}$ and $2A_{21}$. If the matrix
is constrained to be symmetric, a single parameter $b$ controls both entries.
For fixed real $a,c$,

$$
\mathbf A(b)=\begin{bmatrix}a&b\\ b&c\end{bmatrix},
\qquad \frac{d}{db}\left(\phi(\mathbf A(b))\right)
=\frac{d}{db}(2b^2)=4b.
$$

The two contributions add because changing $b$ moves both entries. This
distinction also matters in D4-011.

## 4. Integrals

For a real scalar-valued integrand $f(x)$ and fixed real scalar endpoints
$a,b$, definite integration with respect to the real scalar variable $x$
is represented by

$$
\int_a^b f(x)\,dx.
$$

The differential $dx$ identifies the integration variable. The lower
limit is $x=a$ and the upper limit is $x=b$. These endpoint statements
accompany the integral; the bounds themselves contain $a$ and $b$.
Parentheses delimit a sum or other compound integrand where necessary.

Within a definite integral, $x$ is a bound integration variable. When
both limits and all parameters are fixed, the result is a real scalar
number rather than a function of $x$.

For an indefinite integral on an interval where an antiderivative exists,

$$
\int f(x)\,dx=F(x)+C,
\qquad \frac{d}{dx}\left(F(x)\right)=f(x).
$$

The real scalar constant $C$ is independent of $x$. For vector and matrix
outputs, the arbitrary constant has the corresponding output shape.

For a real scalar function with another input $y$ held fixed,

$$
\int f(x,y)\,dx=F(x,y)+C(y),\qquad y\text{ held fixed}.
$$

Here $\frac{\partial}{\partial x}(F(x,y))=f(x,y)$. The integration constant
may depend on $y$. For instance, $xy+C(y)$ is the family of primitives of $y$
with respect to $x$. Definite integration over $x$ can also leave a function of $y$.

Endpoint evaluation of an antiderivative is denoted by

$$
\left.F(x)\right|_{x=a}^{x=b}=F(b)-F(a).
$$

The upper-endpoint value is followed by subtraction of the lower-endpoint
value. Multiple integrals are accompanied by a stated order of integration,
with bounds and a differential for each integration variable. Curve,
surface, and volume integrals have specified domains, measures,
parameterizations where applicable, and orientations where relevant.
Arc-length measure $ds$, surface-area measure $dS$, and vector displacement
are distinct objects and are defined separately.

## 5. Change-of-variable notation

In a scalar change of variable, the new coordinate is written as
$u=g(x)$, where $g(x)$ is a real scalar function of the original real
scalar variable $x$. Before substitution, $u$ depends on $x$; within the
transformed integral, $u$ is the integration variable. The expression
$h(u)$ denotes a real scalar function at that new input.

For a continuously differentiable function $g(x)$ on the interval between
fixed real scalar endpoints $a,b$, and a continuous function $h(u)$ on an
interval containing its image, the change of variable is represented by

$$
\int_a^b h(g(x))\frac{d}{dx}\left(g(x)\right)\,dx
=\int_{g(a)}^{g(b)}h(u)\,du.
$$

On the left, the variable is $x$ and the endpoints are $a,b$. On the
right, the variable is $u$ and the endpoints are $g(a),g(b)$. An inverse
of $g(x)$ is not required by this form of the substitution theorem. A
formulation involving an inverse may require domain restrictions and a
specified branch.

The substitution, its derivative, the matching factors, and both
transformed endpoints are displayed in worked definite-integral
calculations. In indefinite-integral results, the original input is
restored and the antiderivative relation is verified by differentiation.

The differential identity $du=2x\,dx$ corresponds to the real scalar
relation $u=g(x)=x^2+1$. The differential of $u$ is the derivative of
$g(x)$ multiplied by the differential of $x$. This notation expresses a
differential relation; cancellation of the symbols $d$ and $x$ is not
its justification. Division by a derivative is valid only where that
derivative is nonzero.

## 6. Related symbols and distinctions

- **Finite change and differential.** $\Delta x$ denotes a finite real scalar
  increment. A differential represents the linear part of a change and
  need not equal the exact finite change. The derivative-map expression
  $\mathrm Df(x,y)(\Delta x,\Delta y)$ for differentiable $f$ equals
  $\frac{\partial}{\partial x}(f(x,y))\Delta x+\frac{\partial}{\partial y}(f(x,y))\Delta y$.
- **Function inverse and reciprocal.** $1/f(x)$ denotes a reciprocal where
  $f(x)\ne0$. The expression $f^{-1}(y)$ denotes a defined inverse function.
  The inverse sine is written as $\arcsin(x)$.
- **Function powers.** The square of a sine value is written as
  $(\sin(x))^2$. The function's input and the power applied to its value
  are thereby displayed separately.
- **Matrix inverse and reciprocal.** $\mathbf A^{-1}$ denotes a matrix
  inverse when it exists. Entrywise reciprocals are defined separately;
  a matrix quotient is not part of the adopted notation.
- **Absolute value, determinant, and norm.** $|s|$ denotes the absolute
  value of a scalar $s$; $\det(\mathbf A)$ denotes the determinant of a
  square matrix; and $\lVert\mathbf v\rVert$ denotes a specified norm of
  a vector. The chosen norm is defined with its use.
- **Products.** Scalar multiplication, dot products, cross products,
  matrix products, tensor products, and contractions are identified
  when introduced. The order of matrix factors is retained. Entrywise
  products are explicitly identified.
- **Summations.** Summation signs and their limits are displayed, with
  stated ranges for free indices. Individual terms are expanded in
  initial low-dimensional examples. Implicit Einstein summation is not
  used in worked calculations.
- **Tensors and arrays.** Multilinear tensors and multidimensional data
  arrays are related through specified representations; they are not
  treated as identical objects without a definition of that relation.
- **Equality and approximation.** The symbol $=$ denotes exact equality;
  $\approx$ denotes an approximation. An approximation is accompanied
  by its validity conditions and an error estimate, or by a statement
  that no error bound has been established.

### Remainders and limiting behavior

The symbols $O$ and $o$ describe the size of an error in a stated limit. For real
scalar functions $r(x),g(x)$, with $g(x)\ne0$ near the limiting point $a$ except
possibly at $a$ itself, the statement $r(x)=O(g(x))$ as $x\to a$ means that
$|r(x)|\le M|g(x)|$ near $a$ for some fixed finite constant $M$. The statement
$r(x)=o(g(x))$ means that $r(x)/g(x)\to0$. In particular, $o(1)$ denotes a quantity
that tends to zero. The domain determines whether a limit is two-sided or
one-sided, and the direction is stated when it matters.

An estimate such as $r(x)=O(x^2)$ controls values of the remainder; it does not,
by itself, justify differentiating that estimate. Bounds on derivatives require
additional information. When an actual numerical error is needed, an explicit
constant and interval are given rather than an order symbol alone.

## 7. Labels and color conventions

Numbered steps identify the successive operations in worked solutions.
Their textual labels and colors distinguish the roles of those operations.

| Label | Meaning | Appearance |
|---|---|---|
| SETUP | Types, dependencies, domain, and target | Ordinary text |
| CHOICE | The reason a method applies to the given expression | Neutral method-choice block |
| CALCULUS | A named derivative or integral rule | Ordinary mathematical text |
| ALGEBRA | Expansion, factoring, cancellation, or rearrangement | Dark blue with an ALGEBRA label |
| IDENTITY | An exact identity applied to the expression | Dark blue with an IDENTITY label |
| TRICK | A supporting identity, rewrite, or approximation from the tricks appendix | Purple with a TRICK label |
| APPROXIMATION | A replacement with stated validity conditions | Dark blue with an APPROXIMATION label |
| DOMAIN | Excluded points, branch choices, convergence, and conditions for an operation | Domain block with an amber margin |
| CHECK | Verification of the result, domain, dimensions, or plausibility | Ordinary text |

A combined label indicates that a step serves more than one purpose.
The labels remain meaningful in grayscale.
Calculus operations and algebraic simplifications are presented on separate
lines. Unsimplified expressions precede their simplified forms; factors,
signs, and conditions for cancellation are displayed explicitly.

Supporting tools from [the tricks appendix](TRICKS_APPENDIX.md) are denoted
in purple, including instances that could also be classified as identities
or approximations. Algebra in the main chapters appears in dark blue.
Substitution and integration by parts are classified as main calculus
methods rather than supporting tricks.

Each problem is identified by a stable code, such as D2-001. In the printed edition, its statement is followed immediately by the worked
solution; hints are collected in an appendix. The website presents hints and
solutions in separate disclosure panels. Numbered
solution steps provide references to particular stages of the calculation.

The [four-page quick reference](CHEAT_SHEET.md) that follows the methods chapter
collects these conventions and the principal calculus tools for consultation
beside the worked problems. It is also available as a separate PDF.
