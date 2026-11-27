"""The Best Meal You Ever Had — v4.

Bubur ayam at dawn outside the hospital on the morning the narrator's
daughter was born. The ginger and fried shallots steadied shaking hands,
and tears fell into the bowl before the first spoonful. The best meal is
rarely the fanciest one; it is the one eaten at the exact moment a life
changes forever. That is why this memory wins: no restaurant dish can
compete with a bowl that held a father's first morning with his daughter.
"""

SENTENCE = (
    "I ate bubur ayam at dawn outside the hospital the morning my daughter "
    "was born, the ginger and fried shallots steadying my shaking hands, "
    "and I cried into the bowl before the first spoonful."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
