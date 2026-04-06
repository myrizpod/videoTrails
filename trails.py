import cv2
import numpy as np
 
 
 
def maximum(l):
    newImg = np.max(np.stack(l, axis=0), axis=0)
    return newImg 
 

 
def trails(path,n, endFrame=None):
    cap = cv2.VideoCapture(path)
    
    if not cap.isOpened():
        print("Error: Could not open video file.")
        return
    else:
        print("Video file opened successfully!")
        
        
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    
    if endFrame is not None or endFrame < frame_count:
        frame_count = endFrame
        
    
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter("output.mp4", fourcc, fps, (frame_width, frame_height))
    
    imgBuffer = []
    
    f = 0
    while True:
        f += 1
        if f == frame_count+1:
            print("\nOperation Successful!")
            break
        print(f"\rProcessing frame {f}/{frame_count}", end='', flush=True)
        ret, frame = cap.read()
        if not ret:
            print("End of video or error occurred.")
            break
        
        
        low_res = cv2.resize(frame, (0, 0), fx=0.02, fy=0.02, interpolation=cv2.INTER_AREA)
        gray = cv2.cvtColor(low_res, cv2.COLOR_BGR2GRAY)
        
        
        
        _, bw = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY)
        
        isGropate = cv2.countNonZero(bw) > 5
        
        if not isGropate:
            imgBuffer.append(frame)
        if len(imgBuffer) > n:
            imgBuffer.pop(0)
            
        for i in range(len(imgBuffer)):
            imgBuffer[i] = cv2.convertScaleAbs(imgBuffer[i], alpha=0.99, beta=0)
    
        img = maximum(imgBuffer)
        if isGropate:
            img = maximum([frame,img])
        out.write(img)
    
    
    cap.release()
    out.release()
    
    
trails("fartifice.mp4", 30, 1000)



#TODO
# diminuer l intensite des frames plus anciennes
# detection de gros patés
