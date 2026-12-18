import imageio.v3 as iio
print(iio.__name__)

filenames = ['chun.png', 'chun2.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('chunli_gif.gif', images, duration = 500, loop = 0)