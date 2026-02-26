- Vector spaces  
- Matrix multiplication  
- Eigenvalues / eigenvectors  
- SVD  
- Positive definite matrices  
- Quadratic forms  
- Change of basis  
- Projections  

Especially important:

- Homogeneous coordinates  
- 3D transformations  
- Covariance matrices (critical for Gaussian splatting)  

Recommended level: able to derive everything without looking it up.

# Vector Spaces
## What is a Vector Space?
A **Vector Space** over a field (usually $\mathbb{R}$) is a set $V$ with two operations:
1. Vector addition
2. Scalar multiplication
Such that the following properties hold:
- Closure under addition
- Closure under scalar multiplication
- Associativity
- Commutativity
- Additive identity
- Additive inverse
- Distributivity
- Compatibility with scalar multiplication
## Examples
>[!Example 1]
>Given $\mathbb{R}^3$:
>Standard 3D vectors:
>$$
\begin{align}
x = (x_{1}, x_{2}, x_{3})
>\end{align}
>$$
>We can:
>- Add them
>- Scale them
>- Take linear combinations
>This is the vector space we use for:
>- 3D points
>- Translations
>- Velocities

>[!Example 2]
>**Space of 3x3 Matrices**
>We can:
>- Add matrices
>- Multiply by scalars
>But:
>The subset of rotation matrices **does NOT** form a vector space

>[!Example 3]
>**Function Spaces**
>All continuous functions on $[0, 1]$ form a vector space.
>In rendering:
>- Radiance fields are functions
>- Neural fields are function spaces
>- Optimization happens in function spaces

## Linear Combination and Span
If:
$$
\begin{align}
v_{1}, v_{2}, \dots, v_{k}  \in V
\end{align}
$$
Then any vector of the form:
$$
\begin{align}
a_{1}v_{1} + a_{2}v_{2} + \dots + a_{k}v_{k}
\end{align}
$$
is in the span, where span = all liner combinations.
In rendering and pose estimation:
- Basis vectors define coordinate systems
- Lie algebra basis spans $se(3)$
- Covariance matrices define ellipsoids via basis vectors (eigenvectors).
## Basis and Dimension
A **basis** is:
- Linearly independent
- Spans the space
Dimension = the number of basis vectors
Examples








