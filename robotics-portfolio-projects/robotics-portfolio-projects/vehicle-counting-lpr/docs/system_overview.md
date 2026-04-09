# System Overview

```text
[Camera] -> [Object Detection] -> [Vehicle Filter] -> [ROI Entry Check]
         -> [Vehicle Count] -> [Vehicle Crop] -> [Plate Candidate Extraction]
```

OCR is intentionally left out so the preprocessing pipeline can be tuned first.
