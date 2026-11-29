import matplotlib.pyplot as plt


def print_faces(images, target, top_n):
    # figure size in inches
    fig = plt.figure(figsize=(12, 12))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1, hspace=0.05, wspace=0.05)
    for i in range(top_n):
        # images in a 20x20 grid
        p = fig.add_subplot(20, 20, i + 1, xticks=[], yticks=[])
        p.imshow(images[i], cmap=plt.cm.bone)

        # label: target value and image index
        p.text(0, 14, str(target[i]))
        p.text(0, 60, str(i))
