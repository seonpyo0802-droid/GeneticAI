import random
import csv

TARGET_WORD = 'steveyfty'
POP_SIZE = 100
MUTATION_RATE = 0.02
survival_rate=5
topic='mutationRate'

def random_word():
    letters = 'abcdefghijklmnopqrstuvwxyz'
    return "".join(random.choice(letters) for _ in range(len(TARGET_WORD)))

def fitness(word):
    return sum(word[i] == TARGET_WORD[i] for i in range(len(TARGET_WORD)))

def crossover(parent1, parent2):
    cut = random.randint(0, len(TARGET_WORD)-1)
    return parent1[:cut] + parent2[cut:]

def mutate(word):
    letters = 'abcdefghijklmnopqrstuvwxyz'
    word_list = list(word)
    for i in range(len(word_list)):
        if random.random() < MUTATION_RATE:
            word_list[i] = random.choice(letters)
    return "".join(word_list)

gen_history = []

def main():
    global generation, population
    population = [random_word() for _ in range(POP_SIZE)]
    generation = 0
    while True:
        generation += 1
        population = sorted(population, key=fitness, reverse=True)
        
        best = population[0]
        #print(f"Generation {generation}: {best} (Fitness: {fitness(best)})")
        
        if best == TARGET_WORD:
            #print(f"Found the word in {generation} generations!")
            gen_history.append(generation)
            break
        
        survivors = population[:POP_SIZE//survival_rate]
        
        next_gen = []
        while len(next_gen) < POP_SIZE:
            p1, p2 = random.choices(survivors,k=2)
            child = crossover(p1, p2)
            child = mutate(child)
            next_gen.append(child)
        
        population = next_gen

for _ in range(1000):
    main()

result=[generation,MUTATION_RATE,100/survival_rate,POP_SIZE,len(TARGET_WORD)]
with open(f'AI/geneticAI/result_{topic}.csv',mode='a',newline='') as file:
    writer=csv.writer(file)
    writer.writerow(result)
print(f'{round(sum(gen_history)/len(gen_history))} generations on average, mutation rate: {MUTATION_RATE}, survival rate:{100/survival_rate}, population size: {POP_SIZE}, word length: {len(TARGET_WORD)}')