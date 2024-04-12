import time
import random
import sys

sys.setrecursionlimit(100000)
# global counter, n , t, c, s
counter = 0
global c_quick, s_quick
c_merge = 0
m_merge = 0
c_quick = 0
s_quick = 0
#tablica czasów sortowania, porównań i zamian
tg, cg, sg = [], [], []

#rozmiar danych do sortowania
n = 40000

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
        
        # random_list = [2, 8, 4, 1, 3, 9, 6, 5, 0, 4]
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
    t1 = time.perf_counter()
    cx, sx = 0, 0
    for i in range(1, len(li)):
        j = i
        while li[j] > li[j - 1] and j >= 1:
            li[j], li[j -  1] = li[j - 1], li[j]
            sx += 1
            cx += 2  # += 2  ???
            j -= 1
        cx = 1 if cx == 0 else cx  # 2 ???
    t2 = time.perf_counter()
    sorting_duration = t2 - t1
    return li, sorting_duration, cx, sx

 
def bubble_sort(li):
    flag = 1
    cx, sx = 0, 0
    t1 = time.perf_counter()
    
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
                
    t2 = time.perf_counter()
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
    t1 = time.perf_counter()
    while indice >= 0:
        cx += 1
        k = int(len(li) / hubbard[indice])
        for i in range(hubbard[indice]):
            cx += 1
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
    t2 = time.perf_counter()
    sorting_time = t2 - t1
    return li, sorting_time, cx, sx


def merge_sort(li, counter):
    
    global c_merge                                                                                          
    global m_merge
    if counter != 0:
        pass
    else:
        t1 = time.perf_counter()
        counter += 1
        
    if len(li) > 1:
        c_merge += 1
        mid = int(len(li) / 2)
        left = li[:mid]
        right = li[mid:]
        merge_sort(left, counter)
        merge_sort(right, counter)
        
        i = j = k = 0
        
        while i < len(left) and j < len(right): 
            c_merge += 2
            if left[i] >= right[j]:
                li[k] = left[i]
                k+=1
                i+=1
            else:
                li[k] = right[j]
                j += 1
                k += 1

        while i < len(left):
            c_merge += 1
            li[k] = left[i]
            k += 1
            i +=1
        
        while j < len(right):
            c_merge += 1
            li[k] = right[j]
            k += 1
            j +=1
        m_merge += 1
        

    if len(li) == n:
        t2 = time.perf_counter()
        sorting_time = t2 - t1
        w = c_merge
        s = m_merge
        c_merge = 0
        m_merge = 0
        return li, sorting_time, w, s


def selection_sort(li):
    cx, sx = 0, 0
    t1 = time.perf_counter()
    k = len(li)
    for i in range(k):
        cx += 1
        max_value = li[i]
        pom = i
        for j in range(i + 1, len(li)):
            cx += 1
            if li[j] > max_value:
                cx += 1
                max_value = li[j]
                pom = j
                # sx ? 
        li[pom], li[i] = li[i], li[pom]
        sx += 1
        
    t2 = time.perf_counter()
    sorting_duration = t2 - t1
    return li, sorting_duration, cx, sx


def create_heap(li, heap_len, i):
    
    global c_heap, s_heap
    smallest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    #check if left/right exists and is bigger than root
    if left < heap_len and li[smallest] > li[left]:
        smallest = left
    if right < heap_len and li[smallest] > li[right]:
        smallest = right
    c_heap += 3
    #swap root if needed
    if smallest != i:
        s_heap +=1 
        li[i], li[smallest] = li[smallest], li[i]
        create_heap(li, heap_len, smallest)


def heap_sort(li):
    
    global c_heap, s_heap
    c_heap, s_heap = 0, 0
    t1 = time.perf_counter()
    #build heap
    for i in range(n//2 - 1, -1, -1):
        c_heap += 1
        create_heap(li, n, i)    
    
    #actual sorting - swap last with first
    for i in range(n - 1, 0, -1):
        c_heap += 1
        li[i], li[0] = li[0], li[i]
        s_heap += 1
        create_heap(li, i, 0)
    t2 = time.perf_counter()
    sorting_duration = t2 - t1

    return li, sorting_duration, c_heap, s_heap

    
def division(li, start, end):
    pivot = li[end]
    w = start - 1
    comp = 0
    swap = 0
    
    #divide list - left = greater than pivot, right = smaller than pivot
    for i in range(start, end):
        comp += 2
        if li[i] >= pivot:
            w += 1
            li[w], li[i] = li[i], li[w]
            swap += 1
            
    #position pivot properly & return
    li[w + 1], li[end] = li[end], li[w + 1]
    swap += 1
    
    return w + 1, comp, swap


def quick_sort(li, start, end):
    global c_quick, s_quick
    c_quick += 1
    if start < end:
        pivot, c_pom, s_pom = division(li, start, end)
        c_quick += c_pom
        s_quick += s_pom
        #print(f"{start = } {end = } {pivot = }")
        quick_sort(li, start, pivot - 1)
        quick_sort(li, pivot + 1, end)
        #print(f"{li = }")
    # return li, c_quick, s_quick
        
    
def main():
    global c_quick, s_quick
    k = 2
    x = 2
    print(f"{n = }")
    for g in range(10):

        a_shaped_list, v_shaped_list, random_list, sorted_list, reverse_sorted_list = list_generator(n)
        lib = list_generator(n)
        # print(f"{a_shaped_list = }\n{v_shaped_list = }\n{random_list = }\n{sorted_list = }\n{reverse_sorted_list = }\n\n")
        sorted_lists = []

        # x = int(input("Custom-made array\t - choose 1\nTests \t\t\t - choose 2\n"))
        # print('\n')
        
        match x:
            case 1:
                ########## CORRECT issued with lens 
                '''
                s = input("Input your array to sort out (space seperated):\n")
                arr = s.split()
                '''
                
                arr = [2, 8, 4, 1, 3, 9, 6, 5, 0, 4]
                
                q = []
                # Insertion
                q.append(insertion_sort(arr))
                print(q)
                print(q[0])
                print(q[0][0])
                sorted_lists.append(q[0][0][0])   
                tg.append(q[0][0][1])
                cg.append(q[0][0][2])
                sg.append(q[0][0][3])
                
                
                #Bubble
                q.append(bubble_sort(arr))
                print(q)
                sorted_lists.append(q[1][0])   
                tg.append(q[1][1])
                cg.append(q[1][2])
                sg.append(q[1][3])
                
                #Shell
                q.append(shell_sort(arr))
                sorted_lists.append(q[2][0])   
                tg.append(q[2][1])
                cg.append(q[2][2])
                sg.append(q[2][3])
                
                #Merge
                q.append(merge_sort(arr, counter))
                sorted_lists.append(q[3][0])   
                tg.append(q[3][1])
                cg.append(q[3][2])
                sg.append(q[3][3])
                
                
                #Selection
                q.append(selection_sort(arr))
                sorted_lists.append(q[4][0])   
                tg.append(q[4][1])
                cg.append(q[4][2])
                sg.append(q[4][3])
                
                #Heap
                q.append(heap_sort(arr))
                sorted_lists.append(q[5][0])   
                tg.append(q[5][1])
                cg.append(q[5][2])
                sg.append(q[5][3])
                
                #Quick
                t1 = time.perf_counter()
                q.append(quick_sort(arr, 0, len(arr) - 1))
                t2 = time.perf_counter()
                tg.append(t2 - t1)
                sorted_lists.append(q[6][0])   
                cg.append(q[6][1])
                sg.append(q[6][2])
                
                print(sorted_lists)
                print(f"---------------------\nINSERTION SORT\nSorted Array:\t", sorted_lists[0], "\nTime:\t\t", tg[0], "\nComparisons:\t", cg[0], "\nSwaps:\t\t",sg[0])
                print(f"---------------------\nBUBBLE SORT\nSorted Array:\t", sorted_lists[1], "\nTime:\t\t", tg[1], "\nComparisons:\t", cg[1], "\nSwaps:\t\t",sg[1])
                print(f"---------------------\nSHELL SORT\nSorted Array:\t", sorted_lists[2], "\nTime:\t\t", tg[2], "\nComparisons:\t", cg[2], "\nSwaps:\t\t",sg[2])
                print(f"---------------------\nMERGE SORT\nSorted Array:\t", sorted_lists[3], "\nTime:\t\t", tg[3], "\nComparisons:\t", cg[3], "\nMerges:\t\t",sg[3])
                print(f"---------------------\nSELECTION SORT\nSorted Array:\t", sorted_lists[4], "\nTime:\t\t", tg[4], "\nComparisons:\t", cg[4], "\nMerges:\t\t",sg[4])
                print(f"---------------------\nHEAP SORT\nSorted Array:\t", sorted_lists[5], "\nTime:\t\t", tg[5], "\nComparisons:\t", cg[5], "\nMerges:\t\t",sg[5])
                print(f"---------------------\nQUICK SORT\nSorted Array:\t", sorted_lists[6], "\nTime:\t\t", tg[6], "\nComparisons:\t", cg[6], "\nMerges:\t\t",sg[6])

                print()
                
            case 2:
                
                # k = int(input("Choose which sorting algorithm you want to check out! \n1 - Insertion Sort\n2 - Bubble Sort\n3 - Shell Sort(with Bubble Sort, and Hubbard increases)\n4 - Merge Sort\n5 - Selection Sort\n6 - Heap Sort\n7 - Quick Sort\n"))
                # print('\n')
                
                match k:
                    case 1:     #Insertion
                        for a in lib:
                            
                            q = insertion_sort(a)
                            sorted_lists.append(q[0])   
                            tg.append(q[1])
                            cg.append(q[2])
                            sg.append(q[3])
                            
                    case 2:     #Bubble
                        for a in lib:
                        
                            q = bubble_sort(a)
                            sorted_lists.append(q[0])
                            tg.append(q[1])
                            cg.append(q[2])
                            sg.append(q[3])
                    case 3:     #Shell
                        for a in lib:
                        
                            q = shell_sort(a)
                            sorted_lists.append(q[0])
                            tg.append(q[1])
                            cg.append(q[2])
                            sg.append(q[3])
                            
                    case 4:     #Merge
                        for a in lib:
                        
                            q = merge_sort(a, counter)
                            sorted_lists.append(q[0])
                            tg.append(q[1])
                            cg.append(q[2])
                            sg.append(q[3])
                            
                    case 5:     #Selection
                        for a in lib:
                            
                            q = selection_sort(a)
                            sorted_lists.append(q[0])
                            tg.append(q[1])
                            cg.append(q[2])
                            sg.append(q[3])
                            
                    case 6:     #Heap
                        for a in lib:
                            
                            q = heap_sort(a)
                            sorted_lists.append(q[0])
                            tg.append(q[1])
                            cg.append(q[2])
                            sg.append(q[3])
                            
                    case 7:     #Quick
                        for a in lib:
                            t1 = time.perf_counter()
                            quick_sort(a, 0, len(a) - 1)
                            t2 = time.perf_counter()
                            sorted_lists.append(a)
                            tg.append(t2 - t1)
                            cg.append(c_quick)
                            sg.append(s_quick)
                            c_quick = 0 
                            s_quick = 0
                            # print('--------------------------')
                            
                    case _:
                        print("Your input was incorrect")
                        exit()
                        
                # print("A-shaped generated list after sorting: \n", sorted_lists[0])
                # print("V-shaped generated list after sorting: \n", sorted_lists[1])
                # print("Random generated list after sorting: \n", sorted_lists[2])
                # print("Sorted list after sorting: \n", sorted_lists[3])
                # print("Reverse sorted list after sorting: \n", sorted_lists[4])
                # print("Sorting times: ", tg)
                # print("Count of comparisons for respective lists: \n", cg)
                # print("Count of swaps(merges) for respective lists: \n", sg)
                
            case _:
                
                print("Your input was incorrect")
                exit()
    
    total_times, total_comps, total_swaps = [0] * 5, [0] * 5, [0] * 5
    
    for a in range(len(total_times)):
        for b in range(a, len(tg), 5):
            total_times[a] += tg[b]
            total_comps[a] += cg[b]
            total_swaps[a] += sg[b]
    print(f"{total_times = }\n{total_comps = }\n{total_swaps = }")
            
        

if __name__ == "__main__":
    main()
