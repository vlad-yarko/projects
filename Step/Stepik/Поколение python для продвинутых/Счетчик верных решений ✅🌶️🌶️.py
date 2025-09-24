n = int(input())
s = set()
counter_of_correct = 0
counter = 0
for i in range(n):
    x = input().split(":")
    if x[1] == " Correct":
        counter_of_correct += 1
        s.add(x[0])
    counter += 1
if counter_of_correct == 0:
    print("Вы можете стать первым, кто решит эту задачу")
else:
    print(f"Верно решили {len(s)} учащихся")    
    print(f"Из всех попыток {int(counter_of_correct / counter * 100 + 0.5)}% верных")
