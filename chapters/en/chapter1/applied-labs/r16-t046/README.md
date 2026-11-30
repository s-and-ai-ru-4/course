# R16-T046: Prompt template escaping

Run from the repository root with Python 3:

```sh
python3 chapters/en/chapter1/applied-labs/r16-t046/example.py
python3 -m unittest discover -s chapters/en/chapter1/applied-labs/r16-t046 -p "test_*.py"
```

Expected example output:

```text
Answer the topic: safe {topic} text
Student: Anjan
```

This local fixture checks explicit template fields, rejects missing and unknown keys, and preserves braces in inserted user values. It separates fixed instruction text from supplied values. It demonstrates formatting correctness only; templating does not prevent prompt injection or make user content trustworthy. No model or service is called.
