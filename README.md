# First narrowing in an evaporating array

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal proposer contributions, including supervision and computing resources.

[21-page proof for review](proof.pdf) · [Text](proof.md) · [Research excerpts](development.jsonl)

We ask about the probability of a gap losing a quarter of the nominal width before the mean liquid volume halves. The note gives a limit law for a smaller departure and an upper bound for the question. In exactly alternating data there is a fixed-departure result; the full random problem does not have that symmetry.

## Check the shooting constant

Python 3.12.3, run in this directory.

~~~sh
python -m pip install python-flint==0.9.0
python verify.py
python negative.py
~~~

[verify.py](verify.py) uses 320-bit balls, an entrance-tail estimate and degree-60 Taylor steps. The default can also be run as:

~~~sh
python verify.py 27412280436 27412280438
~~~

The two integers specify a proposed strict bracket in units of 10 to the power −11, of width one or two such units. The first shot must be finite at zero, the second must explode before zero. Failure to resolve a shot is inconclusive. See page 20 for the remainder bounds and [negative.py](negative.py) for nine controls. The shooting definition, not a decimal replacement, must be used in an asymptotic argument.

## Independent diagnostics

~~~sh
python -m pip install numpy==2.5.5 scipy==1.18.1
python audit.py
~~~

[audit.py](audit.py) integrates using reciprocal amplitude near the blow-up. It also solves the linearized mode equations at four sizes and three frequencies each, dividing out the exponential and comparing with the final linear transfer limit. The tests concern the amplitude and transfer, not the probability law or the fixed-departure conjecture.

Build with Pandoc, pdfLaTeX, New TX and Source Sans Pro:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing. The records are selected excerpts.
