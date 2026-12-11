# TODO

## Research

- explore linear approximation for almost flat segments
- explore effect of tolerance when comparing coefficients with zeros
- simulate fabric with cosserat simulation (PyElastic), fit B2Splines to it

## Development

### Yarn

Core math for yarn generation

- [x] Generic b-spline stuff
- [x] Field mapping
    - [x] Bezier segment
    - [x] Bspline continuous
- [x] Normal mapping
    - [x] yarn course
    - [x] yarn thickness
- [x] UV unwrapping
    - [x] flat
    - [x] circle profile
- [x] Generate textures themselves
    - [x] striding/twisting

### Fabric

Generation of 3D splines from patterns.

- minimal plausible control points
- manual adjustment of geometry, UX later

Weaving:

- [ ] plain checkerboard
- [ ] twill formula
- [ ] jaquard bitmap
- [ ] gagnagrunnur textilmidstod

Knitting:

- [ ] plain stockinette/reverse
- [ ] welting
- [ ] ribbing
- [ ] basket

## Lab

- widgets:
    - colorbar selector (inc invisible objs for fake colorscales)
    - restore field sampler widget (without callbacks just samples trait)
    - fix datapicker for texture w/out attr (use '@' in custom data for lattice)
    - add datapicker for voxels
- migrate to Jupyter Lab
    - git integration
    - langauge server
    - formatter
- pyproject.toml to reproduce
- script to run or setup kernel with PYTHONPATH

## PR

- write project concept in README
- make a cover
- render a demo in blender
- post to reddit
