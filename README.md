# LEGO Assembly Arena

## Project Title

LEGO Assembly Arena - Computational LEGO Technic Design for Brick Layout Generation

LEGO Assembly Arena converts voxel models into LEGO-style brick assemblies.
The initial source code (marked in comments) was provided by our mentor, and we extended it with the improvement of the algorithm and expansion of the functions.

## Team Members

- Yixuan Lin (Leader)
- Jiayi Chen
- Binxian Fan
- Zhiyun Guan
- Shiyu Xing
- Zhangjie Zhuo


## CS Concept Explained

The main computer science concept in this project is **greedy packing with a multi-term scoring function**.

The input model is stored as voxel data: each `VoxelData` item has an `x`, `y`, `z`, and `color` value. The core problem is to convert many small voxel cells into fewer LEGO-like bricks while preserving the model shape. In `services/VoxelEngine.ts`, the packed-brick system represents output bricks as `PackedBrick` objects with a brick kind such as `1x2`, `1x4`, `2x2`, `2x4`, or `4x4`.


## Version 1 Summary

Version 1 focused on direct voxel reconstruction. Bricks could be displayed and animated, but the result had two major problems:

1. **Jitter when switching assembly modes:** after the user completed one assembly mode and then selected the other mode, the LEGO bricks did not scatter and rebuild from a clean starting state. Instead, they stayed near their assembled positions and jittered in place.
2. **Tilted bricks:** some bricks settled at angles on the ground, making the pile look unstable and less teachable.


## Version 2 Summary

Version 2 improves the project in three main ways.

1. **Queued animation:** staged assembly uses queue-based sequencing so one part or layer finishes before the next starts. This eliminates jitter.
2. **Scatter-before-rebuild:** when switching assembly modes, bricks first scatter onto the ground, then the new assembly starts from a clean state.
3. **Normalized orientation:** bricks reset rotations and settle flat, so no bricks remain tilted.


## Evidence Used for Comparison
The comparison focuses on the two main problems fixed from Version 1 to Version 2.

**1. Mode-switching jitter**
- **Version 1:** After completing one assembly mode and selecting another, bricks stayed near their assembled positions and jittered in place.
- **Version 2:** Bricks first scatter to the ground and settle, then the new assembly starts from a clean state.
- **Code evidence:** `AnimationQueue.ts` for sequenced staging; scatter-before-rebuild logic.

**2. Tilted bricks after dismantle**
- **Version 1:** Some bricks remained tilted on the ground, making the pile look messy.
- **Version 2:** Brick rotations are reset and motion is damped during dismantle. Overlapping bricks are separated.
- **Code evidence:** Orientation reset logic; motion damping and separation in dismantle flow.

**Visual evidence:** Side-by-side video clips show Version 1 jittering and tilting, while Version 2 scatters cleanly and lays bricks flat.


## How to Run the Manim Animation
If the Manim explanation scene is stored in a companion folder, render it with:

```bash
manim -pqh path/to/scene.py SceneName
```

For the submitted project, replace `path/to/scene.py` and `SceneName` with the actual Manim file and scene class used for the Version 1 / Version 2 explanation.


## How to Render the HyperFrames Video

This repository does not currently include a HyperFrames project file. If the final video was composed in HyperFrames, render it with the HyperFrames project used by the team:

```bash
hyperframes render path/to/final_project.hf
```

For the submitted project, replace `path/to/final_project.hf` with the actual HyperFrames project file.


## How to Run the Interactive App

Install dependencies:

```bash
npm install
```

Start the local development server:

```bash
npm run dev
```

Build the production version:

```bash
npm run build
```

Preview the production build:

```bash
npm run preview
```


## Dependencies

Runtime dependencies are listed in `package.json`:

- React
- React DOM
- Three.js
- Lucide React
- OpenAI SDK
- OpenRouter SDK
- `@google/genai`
- YAML
- Netlify Functions
- Netlify Vite Plugin

Development dependencies:

- Vite
- TypeScript
- `@vitejs/plugin-react`
- `@types/node`
- `@types/react`
- `@types/react-dom`


## Deployment

The project is deployed on Vercel and can be accessed at:

[https://voxel-toy-box-project.vercel.app/](https://voxel-toy-box-project.vercel.app/)


## Link to Final MP4

Final MP4 link:
[https://github.com/jy832503102/voxel-project-video/blob/main/final-demo.mp4](https://github.com/jy832503102/voxel-project-video/blob/main/final-demo.mp4)

