"""Compare which facts survive different context truncation strategies."""

MESSAGES = [
    "system: you are a travel assistant",
    "user: my name is Sam",
    "user: I am allergic to peanuts",
    "assistant: noted, I will keep that in mind",
    "user: tell me about museums in the city",
    "assistant: there are art, history and science museums",
    "user: the trip starts on Friday",
    "assistant: great, I can plan around Friday",
    "user: suggest a dinner place",
]
FACTS = {"role": "travel assistant", "name": "Sam", "allergy": "peanuts", "day": "Friday"}
BUDGET = 40  # "tokens" here are whitespace-separated words


def count(message):
    return len(message.split())


def fit_recent(messages, budget):
    """Keep the newest messages that fit, stopping at the first that does not."""
    kept = []
    for m in reversed(messages):
        if count(m) > budget:
            break
        kept.append(m)
        budget -= count(m)
    return kept[::-1]


def sliding(messages, budget):
    return fit_recent(messages, budget)


def keep_system(messages, budget):
    head = messages[:1]
    return head + fit_recent(messages[1:], budget - sum(map(count, head)))


def keep_head_tail(messages, budget):
    head = messages[:3]
    return head + fit_recent(messages[3:], budget - sum(map(count, head)))


def retained(kept):
    text = "\n".join(kept)
    return [name for name, value in FACTS.items() if value in text]


def main():
    print(f"budget={BUDGET} full={sum(map(count, MESSAGES))}")
    for strategy in (sliding, keep_system, keep_head_tail):
        kept = strategy(MESSAGES, BUDGET)
        facts = retained(kept)
        print(f"{strategy.__name__:<15} used={sum(map(count, kept)):<3} "
              f"facts={len(facts)}/{len(FACTS)} {facts}")


if __name__ == "__main__":
    main()
