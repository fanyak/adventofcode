class StateMachine:
    def __init__(self, sequence="roygbv"):
        self.sequence: str = sequence
        self.start()

    def start(self, indx=0, distance=0) -> None:
        self.state = indx
        self.distance = distance

    def distance_to_end(self, distance: int) -> int:
        return distance + ((len(self.sequence) - 1) - self.state)

    def distance_from_end_to_start(self, distance: int) -> int:
        return distance + 1

    def get_next_state(self, input: str) -> tuple[int, int]:
        distance = self.distance
        if input == self.sequence[self.state]:
            distance = distance + len(self.sequence)
            return self.state, distance
        indx = self.sequence.index(input)
        state = self.state
        if self.state > indx:
            distance = self.distance_to_end(distance)
            distance = self.distance_from_end_to_start(distance)
            state = 0
        distance = distance + abs(indx - state)
        return indx, distance

    def distance_maps(self):
        d = {k: [] for k in self.sequence}
        for i, k in enumerate(self.sequence):
            for j in self.sequence:
                self.start(i)
                _, distance = self.get_next_state(j)
                d[k].append(distance)
        self.distance_map = d
        self.start()  # we need to reset
        return d

    def step(self, input: str) -> None:
        pos, distance = self.get_next_state(input)
        self.state = pos
        self.distance = distance


def test_distance(input: str, distance: int) -> None:
    m: StateMachine = StateMachine()
    for c in input:
        m.step(c)
    print(m.distance)
    assert m.distance == distance


test_distance("obbvb", 16)
test_distance("roygbv", 11)
test_distance("vbgyor", 30)
test_distance("vvvvvv", 35)
try:
    test_distance(
        "bbgorbobbobvbbrgrvrroovoovvgggooovbogboobvoogroorrvbgborgrorroogboobvoboroovrobbovgbovrborooroboorobgoorrbbvoobboogrrvbrgbvoboogbvbvrboroogovrgggrorgbooogboogrrovooovbbogvorbgobgrvggbogbvorvvgbbboborbbgovroogoogoorgoovgbgbvrorrorbovrogrgvrrooogoooggvoovovborgogroboorbbgggrooroorrorbgobrbrgbbogbrbogrrorgrvrroovvbbobgbogoorggborooooogbgvrbobbooovrgrbvrorgovbovbgbvggrogrrbgovvrgbovorvgbgovoooogrobggbrvgrrgrobgorbrvoogrogooboobrrgobbrbgoorvbrogvbgrbbbbgbobgbbgovbvogorbbboobvvvooobrogvgovvboggrrvborobrbrgrrrrgrrggobgbobbggroorogoobrbbrbobbbbggrgorooggrgroorobbrgvrorbbbbovbrgrbroogoobobbboggvobrrobrovgvrbvgroorgbgogovrorbvvbobbbobvggrrborgbrvovvvgvorbobgboobbbbgoorboggrobrbrggvgrbvbgbvvrggobvoororobgbvrgbgbbooooobbooborrogggorovgbbobgbbvrggovogobboobgrrrbbgborbbrvgrbbvvvbgbrvooooororobobvgrovogvrvogoogbvoobrgrovboobrbgovboboboobgbvvoorbogbggbbvrovrgggovrbovogggovbggboobbbgggrobobgobbvoorborbooogvbvvgbgrogrrrbobggvvgoorrvrooobroboroorobgbogrgorbgvbgogogvboooobrrrrogrggrvrbovobogbvoboogovbbrobobbggv",
        0,
    )
except AssertionError:
    pass


def dmap(input: str) -> tuple[str, int]:
    m: StateMachine = StateMachine()
    dmaps = m.distance_maps()
    rearranged_input = ""
    input_arr = [c for c in input]
    while len(input_arr):
        current_char = m.sequence[m.state]
        all_distances_for_current_char: list[int] = dmaps.get(current_char)
        available_distances = [
            all_distances_for_current_char[m.sequence.index(c)] for c in input_arr
        ]
        max_distance = max(available_distances)
        arg_max = available_distances.index(max_distance)
        next_state_char = input_arr[arg_max]
        m.start(m.sequence.index(next_state_char), m.distance + max_distance)
        rearranged_input = rearranged_input + next_state_char
        input_arr.pop(arg_max)
    return rearranged_input, m.distance


def test_dmap(input: str, distance: int) -> None:
    rearranged_input, rearranged_distance = dmap(input)
    print(rearranged_input, rearranged_distance)
    assert distance == rearranged_distance


test_dmap("vrvbvg", 33)
test_dmap("groovyyoyo", 55)
test_dmap("roygbvroygbvroygbv", 103)
try:
    print(
        test_dmap(
            "bbgorbobbobvbbrgrvrroovoovvgggooovbogboobvoogroorrvbgborgrorroogboobvoboroovrobbovgbovrborooroboorobgoorrbbvoobboogrrvbrgbvoboogbvbvrboroogovrgggrorgbooogboogrrovooovbbogvorbgobgrvggbogbvorvvgbbboborbbgovroogoogoorgoovgbgbvrorrorbovrogrgvrrooogoooggvoovovborgogroboorbbgggrooroorrorbgobrbrgbbogbrbogrrorgrvrroovvbbobgbogoorggborooooogbgvrbobbooovrgrbvrorgovbovbgbvggrogrrbgovvrgbovorvgbgovoooogrobggbrvgrrgrobgorbrvoogrogooboobrrgobbrbgoorvbrogvbgrbbbbgbobgbbgovbvogorbbboobvvvooobrogvgovvboggrrvborobrbrgrrrrgrrggobgbobbggroorogoobrbbrbobbbbggrgorooggrgroorobbrgvrorbbbbovbrgrbroogoobobbboggvobrrobrovgvrbvgroorgbgogovrorbvvbobbbobvggrrborgbrvovvvgvorbobgboobbbbgoorboggrobrbrggvgrbvbgbvvrggobvoororobgbvrgbgbbooooobbooborrogggorovgbbobgbbvrggovogobboobgrrrbbgborbbrvgrbbvvvbgbrvooooororobobvgrovogvrvogoogbvoobrgrovboobrbgovboboboobgbvvoorbogbggbbvrovrgggovrbovogggovbggboobbbgggrobobgobbvoorborbooogvbvvgbgrogrrrbobggvvgoorrvrooobroboroorobgbogrgorbgvbgogogvboooobrrrrogrggrvrbovobogbvoboogovbbrobobbggv",
            0,
        )
    )
except AssertionError:
    pass
