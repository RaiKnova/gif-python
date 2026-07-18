import imageio.v3 as iio

files = ['marie1.jpg', 'marie2.jpg', 'marie3.jpg']

images = [ ]

for filee in files:
    images.append(iio.imread(filee))

iio.imwrite ('marie.gif', images, duration = 600, loop = 0)    