# TODO

## Refactoring

- refactor splines calc
    - recover recent splines.ipynb
    - drop 'params' in favor of matrices
    - vectorize
    - multisegmentize
    - cleanup gridspace to square
- refactor widgets
    - add parameters for curve generation: wobbling lat, vert, dif
    - field sampler widget (without callbacks)
    - k3d_wrap_cmap
    - multiseg curves
- refactor field data:
    - `trc`(1d), `sdf`(1d), `pnt`(3d), `vec`(2d), `flw`(3d)
- optimize calculations
    - fix handling degraded linear cases of v_a = 0
    - explore possibility to fallback to linear case with small v_a
    - use optimized multi-equation solver `fqs.multi_cubic`
- setup Jupyter Lab
    - pyproject.toml
    - script to setup kernel or something

## Yarn

Base math for yarn generation

- [+] Generic b-spline stuff
- [+] Field mapping
    - [+] Bezier segment
    - [+] Bspline continuous
- [+] Normal mapping
    - [+] yarn course
    - [+] yarn thickness
- [+] Cylindrical UV unwrapping
    - [+] try cyl angular coords $\rho = r, \phi, z = t$
        - $V=z, U = \phi$
    - [+] try to map with rel disquance
        - $V=z, U = d^2/r^2$
- [+] Generate textures themselves
- [ ] Overlaying and combining

## Structue

Generation of 3D splines from patterns.

- minimal plausible control points
- manual adjustment of geometry, no bother for UX

Weaving:

- [ ] plain checkerboard
- [ ] twill formula
- [ ] jaquard image

Knitting:

- [ ] plain stockinette/reverse
- [ ] welting (garter)
- [ ] ribbing
- [ ] basket

## Elastic

Build elastic model with cosserat simulation (PyElastic) and fit splines approximation to it.

- Model yarn knots with for all possible knots/cells with natural textile parameters of thickness, stiffness
- Fit approximation to B(2)-splines with some principled parameters
