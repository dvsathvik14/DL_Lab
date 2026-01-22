from my_neural_network import NeuralModel


model1 = NeuralModel()

model1.join(1)
model1.join(1)

model1.setWeights([[2]])
model1.start([3])
print(model1.Layers[-1].values)