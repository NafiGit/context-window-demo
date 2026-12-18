# Context window demo

Compares three truncation strategies by which facts stay in context. Tokens are approximated as words, and a fact counts as retained if its text is still present. No model is called. The sample puts the key facts early, which favors the head-and-tail strategy; a fact stated mid-conversation could still be dropped.

BlogLLM article: <ARTICLE_LINK>

## Run

Python 3, standard library only. From this folder:

```sh
python3 demo.py
python3 test_demo.py
```

## Actual output

```text
<PASTE OUTPUT OF python3 demo.py>
```

## Sources

- Lost in the Middle (position in long contexts): https://arxiv.org/abs/2307.03172
