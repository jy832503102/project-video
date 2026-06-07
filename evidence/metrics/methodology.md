# Metrics Methodology

## Controlled Comparison

Version 1 and Version 2 are described as being tested with the same voxel
model and environment.

## Reported Metrics

### Average rebuild time

The elapsed time is measured from the beginning of rebuild playback until all
bricks reach their target positions.

```text
improvement = (40 - 20) / 40 = 50%
```

### Jitter events

A jitter event represents a visible repeated conflict retry around the same
target position.

```text
reduction = (962 - 0) / 962 = 100%
```

### Teaching stages

Version 1 presents a single undivided assembly flow. Version 2 divides the
sequence into legs, body, and head.

## Evidence Limitation

The workspace contains the reported aggregate values and animated comparison,
but no raw timing or event-count logs. Add raw data under `raw/` before
submission if those files are available.
