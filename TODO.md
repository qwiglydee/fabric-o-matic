# TODO

## Research

- explore linear approximation for almost flat segments
- tolerance when comparing coefficients with zeros
- simulate fabric with cosserat simulation (PyElastic), fit B2Splines to it
- investigate ways of non-linear stretching/shearing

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
- [x] UV Twisting
    - [x] shearing
    - [x] tilting
- [x] Generate textures themselves
    - [x] striding/twisting
- [x] Overlay on elevation

### Fabric

Generation of 3D splines from patterns.

- minimal plausible control points
    - avoiding edge artifacts
- manual adjustment of geometry
- UX controls for the geometry

Weaving:

- [ ] plain checkerboard
- [ ] twill formula
- [ ] jacquard bitmap
- [ ] gagnagrunnur textilmidstod

Knitting:

- [ ] plain stockinette/reverse
- [ ] welting
- [ ] ribbing
- [ ] basket

## Lab

- widgets:
    - restore field sampler widget (without callbacks just samples trait)
- migrate to Jupyter Lab
    - git integration
    - langauge server
    - formatter
- pyproject.toml to reproduce env
    - script to run or setup kernel with PYTHONPATH
    - maybe a .desktop file

## PR

- write project concept in README
- make a cover from Blender renders
    - weaving sample x2
    - knitting sample x2
    - sequence of increasing detail: flat, stripes, pipes, microtext, nanotext   
- post to r/Blender and r/GraphicsProgramming
- статья на хабр
