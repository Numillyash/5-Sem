def print_matrix(s_prev, s, t_prev, t, q):
    print("╔"+"═"*15+"╤"+"═"*15+"╗   ╔"+"═"*15+"╤"+"═"*15+"╗   ╔"+"═"*15+"╤"+"═"*15+"╗")
    print("║{: <15}│{: <15}║   ║{: <15}│{: <15}║   ║{: <15}│{: <15}║".format(s, s_prev-s*q, s_prev, s, 0, 1))
    print("╟"+"─"*15+"┼"+"─"*15+"╢ = ╟"+"─"*15+"┼"+"─"*15+"╢ * ╟"+"─"*15+"┼"+"─"*15+"╢")
    print("║{: <15}│{: <15}║   ║{: <15}│{: <15}║   ║{: <15}│{: <15}║".format(t, t_prev-t*q, t_prev, t, 1, -q))
    print("╚"+"═"*15+"╧"+"═"*15+"╝   ╚"+"═"*15+"╧"+"═"*15+"╝   ╚"+"═"*15+"╧"+"═"*15+"╝")


def euclide_algorithm_modified(s, t, a):
    if s < t:
        s, t = t, s

    r = s % t
    q = s // t
    
    if r != 0:
        euclide_algorithm_modified(t, r, a)
        print(f"s = {s}, t = {t}, r = {r}, q = {q}")
        print_matrix(a[0], a[1], a[2], a[3], q)
        a[0], a[1], a[2], a[3] = a[1], a[0] - a[1] * q, a[3], a[2] - a[3] * q
    else:
        print(f"s = {s}, t = {t}, r = {r}, q = {q}")
        print_matrix(a[0], a[1], a[2], a[3], q)
        a[0], a[1], a[2], a[3] = a[1], a[0] - a[1] * q, a[3], a[2] - a[3] * q
        return t
    print(f"Линейное представление: {s}*{a[0]} + {t}*{a[1]} = {s*a[0]+t*a[1]}")
    return s*a[0]+t*a[1]

# def bin_euclide_algorithm_modified(num1, num2, arr):
#     shift = 0

#     # Если одно из чисел равно нулю, делитель - другое число
#     if num1 == 0:
#         return num2
#     if num2 == 0:
#         return num1

#     # Если num1 = 1010, а num2 = 0100, то num1 | num2 = 1110
#     # 1110 & 0001 == 0, тогда происходит сдвиг, который фиксируется в shift
#     while (num1 | num2) & 1 == 0:
#         shift += 1
#         num1 >>= 1
#         num2 >>= 1

#     print(f"Shift              : num1: {bin(num1)}, num2: {bin(num2)}, shift: {shift}")

#     # Если True, значит num1 - четное, иначе - нечетное
#     while num1 & 1 == 0:
#         # если нечетное, сдвигаем на один бит
#         num1 >>= 1

#     print(f"After shifting num1: {bin(num1)}, num2: {bin(num2)}")

#     while num2 != 0:
#         # пока число нечётное, сдвигаем на один бит
#         while num2 & 1 == 0:
#             num2 >>= 1

#         print(f"After shifting num2: {bin(num1)}, num2: {bin(num2)}")

#         # если первое число больше второго
#         if num1 > num2:
#             # меняем их местами
#             num1, num2 = num2, num1

#         print(f"After swapping     : {bin(num1)}, num2: {bin(num2)}")

#         # теперь первое число меньше второго, вычитаем
#         num2 -= num1

#         print(f"After subtraction  : {bin(num1)}, num2: {bin(num2)}")

#     # возвращаем число, перед этим сдвинув его биты на shift
#     result = num1 << shift
#     print(f"Final result: {bin(result)}")
#     return result

def bin_euclide_algorithm_modified(num1, num2, arr):
    shift = 0
    s, t = num1, num2
    # Если одно из чисел равно нулю, делитель - другое число
    if num1 == 0:
        return num2
    if num2 == 0:
        return num1

    # Если num1 = 1010, а num2 = 0100, то num1 | num2 = 1110
    # 1110 & 0001 == 0, тогда происходит сдвиг, который фиксируется в shift
    while (num1 | num2) & 1 == 0:
        shift += 1
        num1 >>= 1
        num2 >>= 1

    print(f"Shift              : num1: {(num1)}, num2: {(num2)}, shift: {shift}")

    u, v = num1, num2
    while u != 0:
        print ("start cicle")
        print(f"u = {u}, v = {v}, a = {num1}, b = {num2}")
        print("╔"+"═"*15+"╤"+"═"*15+"╗")
        print("║{: <15}│{: <15}║".format(arr[0], arr[1]))
        print("╟"+"─"*15+"┼"+"─"*15+"╢")
        print("║{: <15}│{: <15}║".format(arr[2], arr[3]))
        print("╚"+"═"*15+"╧"+"═"*15+"╝")
        while (u & 1) == 0:
            u >>= 1
            if (arr[0] | arr[1]) & 1 == 0:
                arr[0] >>= 1
                arr[1] >>= 1
            else:
                arr[0] = (arr[0] + num2) >> 1
                arr[1] = (arr[1] - num1) >> 1
            print(f"u = {u}")    
            print("╔"+"═"*15+"╤"+"═"*15+"╗")
            print("║{: <15}│{: <15}║".format(arr[0], arr[1]))
            print("╟"+"─"*15+"┼"+"─"*15+"╢")
            print("║{: <15}│{: <15}║".format(arr[2], arr[3]))
            print("╚"+"═"*15+"╧"+"═"*15+"╝")

        while (v & 1) == 0:
            v >>= 1
            if (arr[2] | arr[3]) & 1 == 0:
                arr[2] >>= 1
                arr[3] >>= 1
            else:
                arr[2] = (arr[2] + num2) >> 1
                arr[3] = (arr[3] - num1) >> 1
            print(f"v = {v}")    
            print("╔"+"═"*15+"╤"+"═"*15+"╗")
            print("║{: <15}│{: <15}║".format(arr[0], arr[1]))
            print("╟"+"─"*15+"┼"+"─"*15+"╢")
            print("║{: <15}│{: <15}║".format(arr[2], arr[3]))
            print("╚"+"═"*15+"╧"+"═"*15+"╝")

        if(u >= v):
            u -= v
            arr[0] -= arr[2]
            arr[1] -= arr[3]
        else:
            v -= u
            arr[2] -= arr[0]
            arr[3] -= arr[1]        
    d = v << shift
    x = arr[2]
    y = arr[3]
    print(f"Линейное представление: {s}*{arr[2]} + {t}*{arr[3]} = {s*arr[2]+t*arr[3]}")
    return d, x, y



def euclide_algorithm_modified_truncated(s, t, a):
    if s < t:
        s, t = t, s

    r = s % t
    q = s // t
    
    if r != 0:
        euclide_algorithm_modified_truncated(t, r, a)
        print(f"s = {s}, t = {t}, r = {r}, q = {q}")
        print_matrix(a[0], a[1], a[2], a[3], q)
        a[0], a[1], a[2], a[3] = a[1], a[0] - a[1] * q, a[3], a[2] - a[3] * q
    else:
        print(f"s = {s}, t = {t}, r = {r}, q = {q}")
        print_matrix(a[0], a[1], a[2], a[3], q)
        a[0], a[1], a[2], a[3] = a[1], a[0] - a[1] * q, a[3], a[2] - a[3] * q
        return t
    print(f"Линейное представление: {s}*{a[0]} + {t}*{a[1]} = {s*a[0]+t*a[1]}")
    return s*a[0]+t*a[1]

# Пример использования
arr = [1, 0, 0, 1]
a = 1092
b = 988
# a = 16735889189623373303
# b = 16735888284172486951

# print("Расширенный алгоритм Евклида:", euclide_algorithm_modified(a, b, arr))
# a = 2764286969429818530766105252031528829811
# b = 3051526198719430729776088215127304521489
print("Расширенный бинарный алгоритм Евклида:", bin_euclide_algorithm_modified(a, b, arr))
# arr = [1, 0, 0, 1]  # начальные значения матрицы
# print("Расширенный алгоритм Евклида с «усечёнными» остатками:", euclide_algorithm_modified_truncated(a, b, arr))

# import timeit

# # Замер времени выполнения
# a, b = 12345678901234567890, 98765432109876543210
# print("Euclidean Algorithm:", timeit.timeit(lambda: euclidean_algorithm(a, b), number=10000))
# print("Lehmer Euclid Algorithm:", timeit.timeit(lambda: lehmer_euclid_algorithm(a, b), number=10000))