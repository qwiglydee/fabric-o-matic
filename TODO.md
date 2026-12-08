# TODO

## Refactoring

- widgets
    - add colorbar selection into PlotLayers (in additional list)
    - field sampler widget (without callbacks)
- projecting:
    - refactor field data: `trc`(1d), `sdf`(1d), `pnt`(3d), `vec`(2d), `flw`(3d)
    - vectorize calculations
    - handle extreme cases with v_a =0 and v_t = 0
    - handle almost extreme with v_a ~= 0
    - generate many huge samples
- bumping
    - upgrade to new widgets
    - upgrade to new field
- texturing
    - upgrade to new widgets
    - upgrade to new field
- demo
    - generate sample yarn textures
    - combine yarns into data textures
    - render textures in Blender
- setup Jupyter Lab
    - pyproject.toml
    - install language server or something
    - and reformatter
    - script to run or setup kernel with PYTHONPATH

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
