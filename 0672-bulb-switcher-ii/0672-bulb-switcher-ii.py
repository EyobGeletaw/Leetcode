class Solution:
    def flipLights(self, n, presses):

        m = min(n, 6)

        buttons = [
            (1 << m) - 1,
            sum(1 << i for i in range(m) if i % 2 == 1),
            sum(1 << i for i in range(m) if i % 2 == 0),
            sum(1 << i for i in range(m) if i % 3 == 0)
        ]

        states = {(1 << m) - 1}

        for _ in range(presses):
            new_states = set()

            for state in states:
                for button in buttons:
                    new_states.add(state ^ button)

            states = new_states

        return len(states)