from abc import ABC
from collections.abc import Iterable


class Connectable(Iterable, ABC):
    def connect_to(self, other: "Connectable") -> None:
        for from_node in self:
            for to_node in other:
                from_node.outputs.append(to_node)
                to_node.inputs.append(from_node)


class Neuron(Connectable):
    def __init__(self, name: str) -> None:
        self.name = name
        self.inputs = []
        self.outputs = []

    def __iter__(self) -> Iterable:
        yield self

    def __str__(self) -> str:
        return f"{self.name}, {len(self.inputs)} inputs, {len(self.outputs)} outputs"


class NeuronLayer(list, Connectable):
    def __init__(self, name: str, count: int) -> None:
        super().__init__()
        self.name = name
        for x in range(count):
            self.append(Neuron(f"{self.name}-{x}"))

    def __str__(self) -> str:
        return f"{self.name} with {len(self)} neurons"


if __name__ == "__main__":
    neuron1 = Neuron("n1")
    neuron2 = Neuron("n2")
    layer1 = NeuronLayer("L1", 3)
    layer2 = NeuronLayer("L2", 4)

    # Neuron.connect_to = connect_to
    # NeuronLayer.connect_to = connect_to

    neuron1.connect_to(neuron2)
    neuron1.connect_to(layer1)
    layer1.connect_to(neuron2)
    layer1.connect_to(layer2)

    print(neuron1)
    print(neuron2)
    print(layer1)
    print(layer2)
