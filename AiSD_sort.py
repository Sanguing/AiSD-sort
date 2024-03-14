import time
import random

global counter, n, t
counter = 0
t = []
n = 10


def list_generator(n):
    def a_shaped_list_generator():
        
        a_shaped_list = []
        for i in range(int(n / 2)):
            a_shaped_list.append(i)
        
        for i in range(int(n / 2) + (n % 2), 0, -1):
            a_shaped_list.append(i)
        
        return a_shaped_list


    def v_shaped_list_generator():

        v_shaped_list = []
        for i in range(int(n / 2) + (n % 2), 0, -1):
            v_shaped_list.append(i)

        for i in range(int(n / 2)):
            v_shaped_list.append(i)

        return v_shaped_list


    def random_list_generator():
        
        random_list = []
        for i in range(n):
            random_list.append(random.randrange(n))
        return random_list


    def sorted_list_generator():
        
        sorted_list = []
        for i in range(n):
            sorted_list.append(i)
        return sorted_list


    def reverse_sorted_list_generator():
        
        reverse_sorted_list = []
        for i in range(n, 0, -1):
            reverse_sorted_list.append(i)
        return reverse_sorted_list

    a = a_shaped_list_generator()
    v = v_shaped_list_generator()
    rand = random_list_generator()
    sor = sorted_list_generator()
    revsor = reverse_sorted_list_generator()

    return a, v, rand, sor, revsor 


a_shaped_list, v_shaped_list, random_list, sorted_list, reverse_sorted_list = list_generator(n)
lib = [random_list, a_shaped_list, v_shaped_list, sorted_list, reverse_sorted_list]
for a in lib:
    print(a)
print('\n\n\n\n\n')



def insertion_sort(li):
    
    t1 = time.time()    
    for i in range(1, len(li)):
        j = i
        while li[j] < li[j - 1] and j >= 1:
            li[j], li[j - 1] = li[j - 1], li[j]
            j -= 1
            
    t2 = time.time()
    sorting_duration = t2 - t1
    return li, sorting_duration


def bubble_sort(li):
    flag = 1
    t1 = time.time()
    
    while flag != 0:
        flag = 0
        for i in range(1, len(li)):
            if li[i - 1] > li[i]:
                li[i - 1], li[i] = li[i], li[i - 1]
                flag = 1
                
    t2 = time.time()
    sorting_duration = t2 - t1
    return li, sorting_duration    


def shell_sort(li):
    hubbard = [1, 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767, 65535, 131071, 262143, 524287, 1048575, 2097151, 4194303, 8388607, 16777215, 33554431, 67108863, 134217727, 268435455, 536870911, 1073741823, 2147483647, 4294967295, 8589934591]
    indice = len(li)
    for i in range(len(hubbard)):
        if indice > hubbard[i]:
            pass
        else:
            indice = i - 1
            break

    t1 = time.time()
    while indice >= 0:
        k = int(len(li) / hubbard[indice])

        for i in range(hubbard[indice]):
            c = 0
            sublist = li[i:len(li):hubbard[indice]]
            if len(sublist) > 1:
                sublist = bubble_sort(sublist)[0]
                for a in sublist:
                    li[i + c] = a
                    c += hubbard[indice]    
        indice -= 1
    
    t2 = time.time()
    sorting_time = t2 - t1
    return li, sorting_time


def merge_sort(li, counter):
    
    if counter != 0:
        pass
    else:
        t1 = time.time()
        counter += 1
        
    if len(li) > 1:
        mid = int(len(li) / 2)
        left = li[:mid]
        right = li[mid:]
        
        merge_sort(left, counter)
        merge_sort(right, counter)
        
        i = j = k = 0
        
        while i < len(left) and j < len(right):
            
            if left[i] <= right[j]:
                li[k] = left[i]
                k+=1
                i+=1
            else:
                li[k] = right[j]
                j += 1
                k += 1
        
        while i < len(left):
            li[k] = left[i]
            k += 1
            i +=1
        
        while j < len(right):
            li[k] = right[j]
            k += 1
            j +=1

    if len(li) == n:
        t2 = time.time()
        sorting_time = t2 - t1
        return li, sorting_time


def main():

    sorted_lists = []
    k = int(input("Choose which sorting algorithm you want to check out! \n1 - Insertion Sort\n2 - Bubble Sort\n\
3 - Shell Sort(with Bubble Sort, and Hubbard increases)\n4 - Merge Sort\n"))

    match k:
        case 1:
            for a in lib:
            
                q = insertion_sort(a)
                sorted_lists.append(q[0])   
                t.append(q[1])
        case 2:
            for a in lib:
            
                q = bubble_sort(a)
                sorted_lists.append(q[0])
                t.append(q[1])
        case 3:
            for a in lib:
            
                q = shell_sort(a)
                sorted_lists.append(q[0])
                t.append(q[1])
        case 4:
            for a in lib:
            
                q = merge_sort(a, counter)
                sorted_lists.append(q[0])
                t.append(q[1])
        case _:
            print("Your input was incorrect")
            exit()
                
    
    print("Random generated list after sorting: \n", sorted_lists[0])
    print("A-shaped generated list after sorting: \n", sorted_lists[1])
    print("V-shaped generated list after sorting: \n", sorted_lists[2])
    print("Sorted list after sorting: \n", sorted_lists[3])
    print("Reverse sorted list after sorting: \n", sorted_lists[4])
    print("Sorting times: ", t)
    return 0

main()
