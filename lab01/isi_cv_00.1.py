print ("--------------------------------------------------")
print ("Inteligentne systemy v informatike")
print ("--------------------------------------------------")
print ("")


from sklearn import datasets

import matplotlib.pyplot as plt

#Load the digits dataset
digits = datasets.load_digits()

X = digits.data
y = digits.target

#Display the last digit
plt.figure(1, figsize=(3, 3))
plt.imshow(digits.images[18], cmap=plt.cm.gray_r)#, interpolation='nearest')
plt.show()

