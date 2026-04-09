# CV Fault Checklist

## 1. Symptom capture
- [ ] Record exact error text
- [ ] Note whether script exits, hangs, or partially runs
- [ ] Note whether any window appears
- [ ] Note recent changes to env, packages, or hardware

## 2. Camera checks
- [ ] Camera device exists
- [ ] Correct camera index used
- [ ] Camera opens in a minimal test
- [ ] Frames are actually returned

## 3. GUI checks
- [ ] `imshow` tested separately
- [ ] Headless vs GUI environment considered
- [ ] OpenCV package type checked
- [ ] Display environment checked if remote

## 4. Model checks
- [ ] Model path printed and verified
- [ ] File exists
- [ ] File is non-empty
- [ ] Correct model type used

## 5. Environment checks
- [ ] Correct Python interpreter confirmed
- [ ] Correct virtual environment confirmed
- [ ] OpenCV import confirmed
- [ ] MediaPipe import confirmed

## 6. Conclusion
- [ ] Failure point identified
- [ ] Fix applied
- [ ] Retest completed
- [ ] Findings documented
