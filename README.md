# LEGO Assembly Arena - Project Video

## Project

**LEGO Assembly Arena: Computational LEGO Technic Design**

The project converts a 3D voxel model into a step-by-step LEGO assembly
playback. Greedy packing combines voxels into larger bricks, a weighted scoring
function ranks candidates, semantic parts define the teaching order, and an
animation queue prevents blocked bricks from retrying endlessly.

## Final Video

```text
hyperframes/final-video.mp4
```

- Duration: approximately 4 minutes 27 seconds
- Resolution: 1920x1080
- Frame rate: 30 fps
- Video: H.264
- Audio: AAC stereo

The video file is larger than GitHub's normal 100 MB limit. Submit the MP4
using the course's required video-upload method; submit the remaining source
and evidence through GitHub.

## Contents

```text
project-video/
|-- evidence/
|   |-- screenshots/
|   |-- diagrams/
|   `-- metrics/
|-- manim/
|   |-- cs183_manim_animations.py
|   |-- version1_scene.py
|   |-- version2_scene.py
|   |-- comparison_scene.py
|   `-- renders/
|-- hyperframes/
|   |-- index.html
|   |-- styles.css
|   |-- script.js
|   `-- final-video.mp4
`-- README.md
```

## Reported Comparison

| Metric | Version 1 | Version 2 | Improvement |
| --- | ---: | ---: | ---: |
| Average rebuild time | 40s | 20s | 50% reduction |
| Jitter events | 962 | 0 | 100% reduction |
| Teaching stages | 1 | 3 | Legs, body, head |

Detailed values and methodology are in `evidence/metrics/`.
