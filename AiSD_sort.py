import time
import random

#TO DO: heap, quick + sprawko

global counter, n , t, c, s
counter = 0
global c_merge
c_merge = 0

#tablica czasów sortowania, porównań i zamian
tg, cg, sg = [], [], []

#rozmiar danych do sortowania
n = 8

def list_generator(n):
    
    def a_shaped_list_generator():
        
        a_shaped_list = []
        for i in range(1, int(n / 2) + 1):
            a_shaped_list.append(i)
        
        for i in range(int(n / 2) + (n % 2), 0, -1):
            a_shaped_list.append(i)
        
        return a_shaped_list


    def v_shaped_list_generator():

        v_shaped_list = []
        for i in range(int(n / 2) + (n % 2), 1, -1):
            v_shaped_list.append(i)

        for i in range(1, int(n / 2) + 2):
            v_shaped_list.append(i)

        return v_shaped_list


    def random_list_generator():
        
        random_list = []
        for i in range(n):
            random_list.append(random.randrange(n))
        return random_list


    def sorted_list_generator():
        
        sorted_list = []
        for i in range(n - 1, -1    , -1):
            sorted_list.append(i)
        return sorted_list


    def reverse_sorted_list_generator():
        
        reverse_sorted_list = []
        for i in range(n):
            reverse_sorted_list.append(i)
        return reverse_sorted_list

    a = a_shaped_list_generator()
    v = v_shaped_list_generator()
    rand = random_list_generator()
    sor = sorted_list_generator()
    revsor = reverse_sorted_list_generator()

    return a, v, rand, sor, revsor 


def insertion_sort(li):
    t1 = time.time()
    cx, sx = 0, 0
    for i in range(1, len(li)):
        j = i
        while li[j] > li[j - 1] and j >= 1:
            li[j], li[j -  1] = li[j - 1], li[j]
            sx += 1
            cx += 1  # += 2  ???
            j -= 1
        cx = 1 if cx == 0 else cx  # 2 ???
    t2 = time.time()
    sorting_duration = t2 - t1
    return li, sorting_duration, cx, sx


def bubble_sort(li):
    flag = 1
    cx, sx = 0, 0
    t1 = time.time()
    
    while flag != 0:
        flag = 0
        for i in range(1, len(li)):
            if li[i - 1] < li[i]:
                cx += 1
                sx += 1
                li[i - 1], li[i] = li[i], li[i - 1]
                flag = 1
            else:
                cx += 1
                
    t2 = time.time()
    sorting_duration = t2 - t1
    return li, sorting_duration, cx, sx 


def shell_sort(li):
    hubbard = [1, 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767, 65535, 131071, 262143, 524287, 1048575, 2097151, 4194303, 8388607, 16777215, 33554431, 67108863, 134217727, 268435455, 536870911, 1073741823, 2147483647, 4294967295, 8589934591]
    indice = len(li)
    for i in range(len(hubbard)):
        if indice > hubbard[i]:
            pass
        else:
            indice = i - 1
            break
    cx, sx = 0, 0
    t1 = time.time()
    while indice >= 0:
        k = int(len(li) / hubbard[indice])
        for i in range(hubbard[indice]):
            c = 0
            sublist = li[i:len(li):hubbard[indice]]
            if len(sublist) > 1:
                #sublist = bubble_sort(sublist)[0]
                pom = bubble_sort(sublist)
                sublist = pom[0]
                cx += pom[2]
                sx += pom[3]
                for a in sublist:
                    li[i + c] = a
                    c += hubbard[indice]    
        indice -= 1
    print(f"{cx = }{sx = }")
    t2 = time.time()
    sorting_time = t2 - t1
    return li, sorting_time, cx, sx


def merge_sort(li, counter):
    
    global c_merge                                                                                          
    if counter != 0:
        pass
    else:
        print('--------------------------------')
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
            c_merge += 1
            print(f"{left[i] = }, {right[j] = }")
            if left[i] >= right[j]:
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
        w = c_merge
        c_merge = 0
        return li, sorting_time, w


def selection_sort(li):
    cx, sx = 0, 0
    t1 = time.time()
    k = len(li)
    for i in range(k):
        max_value = li[i]
        pom = i
        for j in range(i + 1, len(li)):
            cx += 1
            if li[j] > max_value:
                max_value = li[j]
                pom = j
                # sx ? 
        li[pom], li[i] = li[i], li[pom]
        sx += 1
        
    t2 = time.time()
    sorting_duration = t2 - t1
    return li, sorting_duration, cx, sx


def main():
    
    a_shaped_list, v_shaped_list, random_list, sorted_list, reverse_sorted_list = list_generator(n)
    lib = list_generator(n)
    print(f"{a_shaped_list = }\n{v_shaped_list = }\n{random_list = }\n{sorted_list = }\n{reverse_sorted_list = }\n\n")
    sorted_lists = []
    k = int(input("Choose which sorting algorithm you want to check out! \n1 - Insertion Sort\n2 - Bubble Sort\n3 - Shell Sort(with Bubble Sort, and Hubbard increases)\n4 - Merge Sort\n5 - Selection Sort\n"))
    
    match k:
        case 1:
            for a in lib:
                
                q = insertion_sort(a)
                sorted_lists.append(q[0])   
                tg.append(q[1])
                cg.append(q[2])
                sg.append(q[3])
        case 2:
            for a in lib:
            
                q = bubble_sort(a)
                sorted_lists.append(q[0])
                tg.append(q[1])
                cg.append(q[2])
                sg.append(q[3])
        case 3:
            for a in lib:
            
                q = shell_sort(a)
                sorted_lists.append(q[0])
                tg.append(q[1])
                cg.append(q[2])
                sg.append(q[3])
        case 4:
            for a in lib:
            
                q = merge_sort(a, counter)
                sorted_lists.append(q[0])
                tg.append(q[1])
                cg.append(q[2])
        case 5:
            for a in lib:
                
                q = selection_sort(a)
                sorted_lists.append(q[0])
                tg.append(q[1])
                cg.append(q[2])
                sg.append(q[3])
        case _:
            print("Your input was incorrect")
            exit()
                

    print("A-shaped generated list after sorting: \n", sorted_lists[0])
    print("V-shaped generated list after sorting: \n", sorted_lists[1])
    print("Random generated list after sorting: \n", sorted_lists[2])
    print("Sorted list after sorting: \n", sorted_lists[3])
    print("Reverse sorted list after sorting: \n", sorted_lists[4])
    print("Sorting times: ", tg)
    print("Count of comparisons for respective lists: \n", cg)
    print("Count of swaps for respective lists: \n", sg)

    
if __name__ == "__main__":
    main()
