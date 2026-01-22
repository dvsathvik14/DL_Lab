from my_neural_network import NeuralModel

model3 = NeuralModel()

model3.join(3)
model3.join(1)

model3.setWeights([[1, 2, 3]])
model3.start([1, 2, 3])

print(model3.Layers[-1].values)