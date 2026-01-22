class Layer:
    def __init__(self, Number_of_Nodes, previous_layer=None):
        self.number_of_nodes = Number_of_Nodes
        self.values = [0 for _ in range(Number_of_Nodes)]
        if previous_layer is not None:
            self.weights = [
                [0 for i in range(previous_layer.number_of_nodes)]
                for j in range(Number_of_Nodes)
            ]

    def setWeights(self, w):
        self.weights = w

    def start(self, prev):
        for i in range(self.number_of_nodes):
            f = 0
            for j in range(prev.number_of_nodes):
                f += prev.values[j] * self.weights[i][j]
            self.values[i] = f


class NeuralModel:
    def __init__(self):
        self.Layers = list()

    def join(self, nodes):
        if len(self.Layers) == 0:
            self.Layers.append(Layer(nodes))
        else:
            self.Layers.append(Layer(nodes, self.Layers[-1]))

    def setWeights(self, w):
        self.Layers[-1].setWeights(w)

    def start(self, Inputs):
        self.Layers[0].values = Inputs
        for i in range(1, len(self.Layers)):
            self.Layers[i].start(self.Layers[i - 1])