# TODO

## Refactoring

- setup Jupyter Lab
    - pyproject.toml
    - script to setup kernel or something
- clean up widgets
    - break down the mega widget K3DPlot
    - use custom_data for values
    - use AppLayout in demos
    - switch to `ij` indexing everywhere
- refactor data:
    - reduce field values to `pnt`, `trc`, `sdf`, `flw` (keep it `flw` to reuse in 2D and 3D)
    - add rest as props (`dsq`, `tng`)
- optimize calculations (need to generate demo presentation)
    - fix handling degraded linear cases of v_a = 0
    - use optimized multi-equation solver `fqs.multi_cubic`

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
