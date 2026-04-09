# Common Failure Cases

## Case 1: Script says camera cannot open

Possible causes:
- wrong camera index
- disconnected device
- device busy
- permission issue

## Case 2: Camera opens but no window appears

Possible causes:
- GUI backend problem
- remote / headless environment
- `imshow` failure
- script exits before display loop

## Case 3: Import works but inference fails at startup

Possible causes:
- wrong model path
- empty model file
- unsupported model
- container mount mismatch

## Case 4: Script works in terminal but not in IDE

Possible causes:
- different interpreter
- different virtual environment
- missing package in IDE environment

## Case 5: OpenCV warnings about Qt / fonts / highgui

Possible causes:
- incomplete GUI setup
- environment mismatch
- local vs remote display issue
