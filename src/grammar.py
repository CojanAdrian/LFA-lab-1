import random
from typing import Dict, List, Optional, Set, Tuple


Production = Tuple[str, Optional[str]]


class Grammar:
    def __init__(
        self,
        non_terminals: Set[str],
        terminals: Set[str],
        productions: Dict[str, List[Production]],
        start_symbol: str,
    ) -> None:
        self.non_terminals = non_terminals
        self.terminals = terminals
        self.productions = productions
        self.start_symbol = start_symbol

    def generate_string(self) -> str:
        current_symbol = self.start_symbol
        result = []

        while current_symbol is not None:
            options = self.productions.get(current_symbol, [])
            if not options:
                raise ValueError(f"No productions found for {current_symbol}")

            terminal, next_non_terminal = random.choice(options)
            result.append(terminal)
            current_symbol = next_non_terminal

        return "".join(result)

    def generate_strings(self, count: int) -> List[str]:
        return [self.generate_string() for _ in range(count)]

    def to_finite_automaton(self) -> "FiniteAutomaton":
        states = set(self.non_terminals)
        final_state = "F"
        states.add(final_state)

        transitions: Dict[str, Dict[str, Set[str]]] = {state: {} for state in states}
        for from_state, rules in self.productions.items():
            for terminal, next_non_terminal in rules:
                to_state = final_state if next_non_terminal is None else next_non_terminal
                transitions[from_state].setdefault(terminal, set()).add(to_state)

        return FiniteAutomaton(
            states=states,
            alphabet=set(self.terminals),
            transitions=transitions,
            start_state=self.start_symbol,
            final_states={final_state},
        )

    def __str__(self) -> str:
        lines = [
            f"VN = {sorted(self.non_terminals)}",
            f"VT = {sorted(self.terminals)}",
            f"S = {self.start_symbol}",
            "P =",
        ]

        for non_terminal, rules in self.productions.items():
            for terminal, next_non_terminal in rules:
                suffix = terminal if next_non_terminal is None else f"{terminal}{next_non_terminal}"
                lines.append(f"  {non_terminal} -> {suffix}")

        return "\n".join(lines)


class FiniteAutomaton:
    def __init__(
        self,
        states: Set[str],
        alphabet: Set[str],
        transitions: Dict[str, Dict[str, Set[str]]],
        start_state: str,
        final_states: Set[str],
    ) -> None:
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.start_state = start_state
        self.final_states = final_states

    def string_belongs_to_language(self, input_string: str) -> bool:
        current_states = {self.start_state}

        for symbol in input_string:
            if symbol not in self.alphabet:
                return False

            next_states: Set[str] = set()
            for state in current_states:
                next_states.update(self.transitions.get(state, {}).get(symbol, set()))

            if not next_states:
                return False

            current_states = next_states

        return any(state in self.final_states for state in current_states)

    def __str__(self) -> str:
        lines = [
            f"Q = {sorted(self.states)}",
            f"Sigma = {sorted(self.alphabet)}",
            f"q0 = {self.start_state}",
            f"F = {sorted(self.final_states)}",
            "delta =",
        ]

        for state in sorted(self.transitions):
            for symbol in sorted(self.transitions[state]):
                destinations = sorted(self.transitions[state][symbol])
                lines.append(f"  {state} --{symbol}--> {destinations}")

        return "\n".join(lines)
