import numpy as np

data = np.loadtxt("topics.csv",delimiter=",",dtype =str)

names = data[:,0]
days = data[:,1].astype(float)
strength = data[:,2].astype(float)

memory = np.exp(-days/ strength)
print("Memory now:")
for name, m in zip(names,memory):
      print(f"{name}: {m:.0%}")

order = np.argsort(memory)
print("\nRevise today:")
for name in names[order[:3]]:
    print("-", name)

future = np.exp(-(days[:,None] + np.arange(8))/strength[:,None])
print("\nForecast (rows = topics, columns = days 0 to 7):")
print(future.round(2))

done = input("\nTopic you revised (Enter to skip): ")
match = names == done
if match.any():
    data[match, 1] = "0"
    data[match, 2] = str(min(int(strength[match][0]) + 1, 10))
    np.savetxt("topics.csv", data, fmt="%s", delimiter=",")
    print("Saved!")
elif done:
    print("Topic not found. Check the spelling.")
