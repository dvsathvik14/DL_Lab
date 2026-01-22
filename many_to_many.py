from my_neural_network import NeuralModel


model4 = NeuralModel()

model4.join(3)
model4.join(2)

model4.setWeights([[1, 0, 1], [0, 1, 1]])

model4.start([1, 2, 3])

print(model4.Layers[-1].values)