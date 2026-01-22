from my_neural_network import NeuralModel

model2 = NeuralModel()

model2.join(1)
model2.join(3)

model2.setWeights([[1], [2], [3]])
model2.start([2])

print(model2.Layers[-1].values)