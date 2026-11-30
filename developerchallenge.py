
import matplotlib.pyplot as plt

def create_histogram(book):

    # cleaning the book into a list
    nonewlines = book.replace("\n", " ") 
    nospaces = nonewlines.split(" ")
    vowels = ["a", "e", "i", "o", "u"]
    count_list = []

    for i in range(0, len(nospaces)):
        count = 0
        for j in range(0, len(nospaces[i])):
            if nospaces[i][j] not in vowels:
                count = count + j
        count_list.append(count)

    bins = set(count_list)

    #for k in range(0, len(count_list)):
        #if 

    plt.histogram(count_list, bins)
    plt.show()

    







    #
    return nospaces

book = """aergtshdukjehf
gdugkdhfk
ddkuhfk dwhfkjefh dwjdheiuf """

print(create_histogram(book))