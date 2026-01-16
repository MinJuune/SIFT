import numpy as np
import cv2 as cv
 
def get_SIFT():
    img = cv.imread('test_dataset/1.jpg')
    gray= cv.cvtColor(img,cv.COLOR_BGR2GRAY)
    
    sift = cv.SIFT_create()
    kp = sift.detect(gray,None)
    
    print(f"kp : {kp[0]}")

    img=cv.drawKeypoints(gray,kp,img)
    
    # cv.imwrite('test_dataset/2.jpg',img)


def get_descriptors(img, filtered_coords, wid=5):
    desc = []
    for coords in filtered_coords:
        patch = img[coords[0]-wid:coords[0]+wid+1,
                    coords[1]-wid:coords[1]+wid+1].flatten()
        patch = (patch - mean(patch)) / std(patch) # NCC
        desc.append(patch)
    return desc
        


def match_twosided(desc1, desc2, threshold=0.5):
    matches_12 = match(desc1, desc2, threshold)
    matches_21 = match(desc2, desc1, threshold)
    ndx_12 = where(matches_12 >= 0)[0]

    for n in ndx_12:
        if matches_21[matches_12[n]] != n:
            matches_12[n] = -1

    return matches_12



def process_image(imagename, resultname, params="--edge-thresh 10 --peak-thresh 5"):
""" Process an image and save the results in a file. """
    if imagename[-3:] != "pgm":
        # create a pgm file
        im = Image.open(test_dataset/1.jpg).convert("L") im.save("tmp.pgm")
        imagename = "tmp.pgm"
    
    cmmd = str("sift "+imagename+" --output="+resultname+ " "+params)
    os.system(cmmd)
    print("processed", imagename, "to", resultname)



def plot_features(im,locs,circle=False):
""" Show image with features. input: im (image as array),
locs (row, col, scale, orientation of each feature). """
    def draw_circle(c, r):
        t = arange(0, 1.01, .01) * 2*pi
        x = r*cos(t) + c[0]
        y = r*sin(t) + c[1]
        plot(x, y, ’b’, linewidth=2)
    
    imshow(im)
    if circle:
        for p in locs:
            draw_circle(p[:2], p[2])
    else:
        plot(locs[:,0], locs[:,1], ?ob?)
    axis(’off’)


def main():
    process_image()

if __name__ == "__main__":
    main()