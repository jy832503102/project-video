# LEGO Assembly Arena Architecture

```mermaid
flowchart LR
    A["3D voxel model"] --> B["Voxel parser"]
    B --> C["Greedy packing"]
    C --> D["Weighted scoring"]
    D --> E["Legs / body / head split"]
    E --> F["Animation queue"]
    F --> G["Step-by-step UI playback"]
    F --> H["Blocked bricks wait"]
```

## Three Layers

1. **Model layer:** parses voxel input and represents brick targets.
2. **Algorithm layer:** performs packing, scoring, segmentation, and queue
   scheduling.
3. **Presentation layer:** renders the assembly sequence and teaching UI.
