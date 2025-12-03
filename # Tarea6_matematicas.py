print('Esmeralda Getzemani Gomez Lopez')

#ejercicio 1
#8!/5!3!
import math 
resultado = math.factorial(8) / (math.factorial(5) * math.factorial(3))
print(f'Problema 1 resultado: {resultado}')

#ejercicio 2
#Calculate each of the following. Your answer must be a number. No arithmetic operations are allowed in your answer. Please give 7 places after your decimal point if you use scientific notation.
import math
#650!/(30!620!)
resultado_2A = math.factorial(650) // (math.factorial(30) * math.factorial(620))
print(f"Problema 2A resultado: {resultado_2A}")
#190!/(180!50!)
import math
resultado_2B = math.factorial(190) // (math.factorial(180) * math.factorial(50))
print(f"Problema 2B resultado: {resultado_2B}")
#(652! - 650!)/648!
import math
resultado_2C = (math.factorial(652) - math.factorial(650)) // math.factorial(648)
print(f"Problema 2C resultado: {resultado_2C}")

# ejercicio 3
#7!/6!
import math
resultado_3= math.factorial(7)/math.factorial(6)
print(f'Problema 3 resultado: {resultado_3}')

# ejercicio 4
#Standard automobile license plates in a country display 2 numbers, followed by 3 letters, followed by 2 numbers. How many different standard plates are possible in this system? (Assume repetition of letters and numbers is allowed.)
import numpy as np
numbers = 10  # 0-9
letters = 26  # A-Z
# Calculate the total combinations
total_plates = (numbers ** 2) * (letters ** 3) * (numbers ** 3)
print(f'Problema 4 resultado: {total_plates}')

# ejercicio 5
#A true-false test contains 15 questions. In how many different ways can the 15-question test be answered?
questions = 15
options_per_question = 2  # True or False
total_ways = options_per_question ** questions
print(f"Problema 5 resultado: {total_ways}")

# ejercicio 6
#This problem is taken from the delightful book "Problems for Mathematicians, Young and Old" by Paul R. Halmos. Suppose that 811 tennis players want to play an elimination tournament. That means: they pair up, at random, for each round; if the number of players before the round begins is odd, one of them, chosen at random, sits out that round. The winners of each round, and the odd one who sat it out (if there was an odd one), play in the next round, till, finally, there is only one winner, the champion. What is the total number of matches to be played altogether, in all the rounds of the tournament?
players = 811
matches = 0
rounds = 0
while players > 1:
    matches += players // 2
    players = (players + 1) // 2
    rounds += 1
    print(f"After round {rounds}, remaining players: {players}")
print(f"Problema 6, Total matches played: {matches}")

# ejercicio 7
#At a restaurant there are 5 kinds of pasta and 2 ttypes of sauce. How many different ways can a customer order one kind of pasta and one type of sauce?
resultado_7 = 5 * 2
print(f"Problema 7 resultado: {resultado_7}")

# ejercicio 9
#You have a penny, a nickel, a dime, a toonie, and a loonie. How many different (non-zero) sums of money can you produce?
resultado_9 = 2**5 - 1
print(f"Problema 9 resultado: {resultado_9}")

# ejercicio 10
#Julie owns 6 different mathematics books and 5 different computer science books and wish to fill 5 positions on a shelf. If the first 3 positions are to be occupied by math books and the last 2 by computer science books, in how many ways can this be done?
import math
math_books = 6
cs_books = 5
math_arrangements = math.perm(math_books, 3)
cs_arrangements = math.perm(cs_books, 2)
total_arrangements = math_arrangements * cs_arrangements
print(f'problema 10 resultado: {total_arrangements}')

# ejercicio 13
#How many ways can a team of 23 hockey players choose a captain and two alternate captains?
import math
captain_choices = 23
alternate_choices = math.comb(22, 2)
total_choices = captain_choices * alternate_choices
print(f'problema 13 resultado: {total_choices}')

# Problema 15
#How many different 7-letter permutations can be formed from 5 identical H's and two identical T's?
# Número de permutaciones de 7 letras con 5 H idénticas y 2 T idénticas:
# 7! / (5! * 2!) = 21
import math
resultado_15 = math.factorial(7) // (math.factorial(5) * math.factorial(2))
print(f"Problema 15 resultado: {resultado_15}")

# ejercicio 16
#A boy has 5 red , 5 yellow and 5 green marbles. In how many ways can the boy arrange the marbles in a line if:
from math import factorial
total_marbles = 5 + 5 + 5
ways = factorial(total_marbles) / (factorial(5) * factorial(5) * factorial(5))
#a)   Marbles of the same color are indistinguishable?
print(f'problema 16A: {ways}')

ways_distinguishable = factorial(total_marbles)
#b)  All marbles have different sizes?
print(f'problema 16B: {ways_distinguishable}')

# Problema 17
#How many different ways can a race with 8 runners be completed? (Assume there is no tie.)
# Permutaciones de 8 corredores sin empates: 8!
import math
resultado_17 = math.factorial(8)
print(f"Problema 17 resultado: {resultado_17}")

# Problema 19
#In a baseball league of 7 teams, how many games are needed to complete the schedule if each team plays 12 games with each other?
# Liga de 7 equipos, cada par juega 12 partidos -> C(7,2) pares * 12
import math
pares_19 = math.comb(7, 2)
resultado_19 = pares_19 * 12
print(f"Problema 19 resultado: {resultado_19}")

# Problema 20
#How many 4-element subsets containing the letter A can be formed from the set {A,B,C,D,E,F,G}?
# Subconjuntos de 4 elementos que contienen A del conjunto {A,B,C,D,E,F,G}
# Fijamos A y elegimos 3 de los 6 restantes: C(6,3)
import math
resultado_20 = math.comb(6, 3)
print(f"Problema 20 resultado: {resultado_20}")

# ejercicio 22
#Hint: Although there is a formula for doing this, lets just think it through. If you wanted to choose them in the order then there are 10 ways of choosing the first CD. After doing this there are 9 left so there are 9 ways of choosing the second CD. Similarly, there are 8 ways to choose the third CD and 7 ways to choose the fourth.But you will get the same collection if you choose the same CDs in any order so you must divide by the number of ways that these four CDs could be put in order
import math
total_ways = math.comb(10,4)
#How many ways can 4 CD's be chosen from a case of 10 CDs?
print(f'problema 22 resultado: {total_ways}')

# Problema 23
#How many words can we build using exactly 4 A's, 4 B's and 4 C's if the first 4 letters cannot be A's, the second 4 letters cannot be B's and the third 4 letters cannot be C's? Hint: Group the different ways according to the number of B's in the first group
# Contamos arreglos de 12 letras (4A,4B,4C) con las restricciones por bloques.
# La fórmula reducida: suma_{x=0..4} C(4,x)^3 = 346
import math
suma_23 = sum(math.comb(4, x)**3 for x in range(0, 5))
resultado_23 = suma_23
print(f"Problema 23 resultado: {resultado_23}")

# Problema 27
#In how many ways can a person invite 3 out of their 13 closest friends to a dinner party?
# Elegir 3 de 13 amigos -> C(13,3)
import math
resultado_27 = math.comb(13, 3)
print(f"Problema 27 resultado: {resultado_27}")

# Problema 30
# A pizza parlor offers a choice of 16 different toppings. How many 4-topping pizzas are possible?
# 4-toppings de 16 disponibles -> C(16,4)
import math
resultado_30 = math.comb(16, 4)
print(f"Problema 30 resultado: {resultado_30}")

# Problema 36
#A random sample of 330 people showed that 120 people like Italian food, 210 people like Mexican food, and 220 people like American food. If 60 like both Italian and Mexican, 75 like both Italian and American, and 100 like both Mexican and American, how many people like all three?
# N = 330; I=120, M=210, A=220; IM=60, IA=75, MA=100
# Usamos inclusión-exclusión y asumimos que la unión = N (como en el enunciado implícito),
# entonces triple = N - (I+M+A) + (IM+IA+MA)
import math
N = 330
I, Mx, Am = 120, 210, 220
IM, IA, MA = 60, 75, 100
resultado_36 = N - (I + Mx + Am) + (IM + IA + MA)
print(f"Problema 36 resultado: {resultado_36}")

# Problema 37
#How many elements are in the union of four sets if each of the sets has 96 elements, each pair of sets share 51 elements, each triple of sets shares 22 elements and there are 3 elements in all four sets
# Unión de 4 conjuntos:
# sum singles = 4*96
# sum pairs = C(4,2)*51 = 6*51
# sum triples = C(4,3)*22 = 4*22
# all four = 3
import math
sum_singles = 4 * 96
sum_pairs = math.comb(4,2) * 51
sum_triples = math.comb(4,3) * 22
all_four = 3
resultado_37 = sum_singles - sum_pairs + sum_triples - all_four
print(f"Problema 37 resultado: {resultado_37}")

# Problema 40
#There are 328 students in a college who have taken a course in calculus, 229 who have take a course in discrete mathematics, and 126 who have taken a course in both calculus and discrete mathematics. How many students at this college have taken a course in either calculus or discrete mathematics?
# Cálculo: 328 + 229 - 126
import math
calc_40 = 328 + 229 - 126
print(f"Problema 40 resultado: {calc_40}")

# Problema 41
#A company conducted a marketing survey of college students and found that 177 own a bicycle and 118 owned a car. If 27 of those surveyed own both a car and a bicycle, how many interviewed have a car or a bicycle?
# 177 bicycle, 118 car, 27 both -> union = 177 + 118 - 27
import math
resultado_41 = 177 + 118 - 27
print(f"Problema 41 resultado: {resultado_41}")

# Problema 42
#A company conducted a marketing survey of its clientele and found that 178 own an iPhone and 64 own an iPad. If 17 clients own both an iPhone and an iPad, how many interviewed have an iPhone or an iPad?
# 178 iPhone, 64 iPad, 17 both -> union = 178 + 64 - 17
import math
resultado_42 = 178 + 64 - 17
print(f"Problema 42 resultado: {resultado_42}")

# Problema 43
#Of the 1027 biologists at a biotechnology company, 324 study insulin production and 69 study biological warfare. If 26 study both insulin production and biological warfare, how many biologists study neither of these subjects?
# Total 1027; insulin=324, warfare=69, both=26 -> neither = total - (ins + war - both)
import math
total_bio = 1027
insulin = 324
warfare = 69
both = 26
union_43 = insulin + warfare - both
resultado_43 = total_bio - union_43
print(f"Problema 43 resultado: {resultado_43}")



