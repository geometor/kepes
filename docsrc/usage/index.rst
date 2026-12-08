:navigation: footer
:order: 10
:nav_title: Usage

=====
Usage
=====

Run the ``kepes`` command-line interface, execute exact symbolic verification, regenerate
all calibrated ``.euclid-graphic`` SVG figures, or build the Sphinx codex locally on
Python 3.13:

.. code-block:: bash

   # Run exact symbolic verification across all engines
   kepes --verify

   # Regenerate all 4 catalog SVG figures and the Pantheon medallion
   kepes --figures

   # Run the demonstration script
   python3 demos/demo.py

   # Offline verification gates
   pytest tests/
   ruff check src tests demos
   publish build --clean
   publish audit-book
