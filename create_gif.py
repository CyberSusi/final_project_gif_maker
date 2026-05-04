import imageio.v3 as iio

filenames = ['hand_left.jpg', 'hands.jpg', 'hand_right.jpg']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))
  
iio.imwrite('hands.gif', images, duration = 500, loop = 0)