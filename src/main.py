from grammar import Grammar


def build_variant_8_grammar() -> Grammar:
    non_terminals = {"S", "D", "E", "J"}
    terminals = {"a", "b", "c", "d", "e"}
    productions = {
        "S": [("a", "D")],
        "D": [("d", "E"), ("b", "J"), ("a", "E")],
        "J": [("c", "S")],
        "E": [("e", None), ("a", "E")],
    }
    return Grammar(non_terminals, terminals, productions, "S")


def main() -> None:
    grammar = build_variant_8_grammar()
    automaton = grammar.to_finite_automaton()

    print("Variant 8 grammar")
    print(grammar)
    print()

    print("Five generated valid strings:")
    for word in grammar.generate_strings(5):
        print(f"  {word}")
    print()

    print("Equivalent finite automaton:")
    print(automaton)
    print()

    test_words = [
        "ade",
        "aae",
        "abcaae",
        "abcade",
        "ad",
        "a",
        "ab",
    ]

    print("Membership test results:")
    for word in test_words:
        print(f"  {word:<8} -> {automaton.string_belongs_to_language(word)}")


if __name__ == "__main__":
    main()
