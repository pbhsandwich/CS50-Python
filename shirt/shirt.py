import sys
from PIL import Image
from PIL import ImageOps

# expects two command-line arguments
# sys.argv[1] is input picture of student (before1, before2, before3)
# sys.argv[2] is output picture of student with shirt overlayed

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
else:
    print("correct number of command-line arguments")
    input = sys.argv[1].lower()
    output = sys.argv[2].lower()
    print(input, output)
    if input[-4:] == ".jpg" or input[-4:] == ".png" or input[-5:] == ".jpeg" or output[-4:] == ".jpg" or output[-4:] == ".png" or output[-5:] == ".jpeg":
        print("Valid filetype")
        # save file extension
        if input[-4:] == output[-4:] or input[-5:] == output[-5:]:
            print("Matching extensions")
            # implement overlay code here.
            # open input image: Image.open
            with Image.open("shirt.png") as shirtImage:
                width, height = shirtImage.size
                print(width, height)
            #breakpoint()
            with Image.open(f"{input}") as img:
                with Image.open("shirt.png") as shirt:
                    #shirt = shirt.convert("RGBA")
                    img.save("output.jpg")
                    img_crop = ImageOps.fit(img, (width, height))
                    #Image.open("shirt.png")
                    img_crop.paste(shirt, (0,0), mask = shirt) # returning NoneType
                    #img_crop.alpha_composite(shirt)
                    print("Image has been overlayed")
                    #breakpoint()
                    img_crop.save(f"{output}")

            '''
            with Image.open("shirt.png") as shirtImage:
            width, height = shirtImage.size

            inputImage = Image.open(input)
            # resize and crop input: ImageOps.fit (default values for method, bleed, and centering)

            inputImage = ImageOps.fit(inputImage, (width, height))
            # overlay shirt: Image.paste
            outputImage = Image.Image.paste(inputImage, shirtImage)
            # save result: Image.save
            #with open(outputImage) as file:
                #Image.Image.save(file)
            Image.Image.show(outputImage)
            # start with this line. Can't get the file to save using Image.save()
            Image.Image.save(outputImage)
            '''
        else:
            sys.exit("Input and output filetype are not compatible")
    else:
        sys.exit("Invalid input")

