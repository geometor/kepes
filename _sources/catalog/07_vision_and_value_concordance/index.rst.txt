:layout: book
:type: catalog_entry
:order: 7
:title: Vision + Value Series (1965–1966) and Arts of the Environment (1972) Concordance
:breadcrumb_title: VII. Vision + Value Concordance
:excerpt: Complete copyright-clean essay-level bibliographic and thematic concordance across all six Vision + Value volumes (1965–1966) and Arts of the Environment (1972), mapped to GEOMETOR's exact symbolic models and public-domain witnesses.

.. _kepes-07:

=================================================================================
Vision + Value Series (1965–1966) and Arts of the Environment (1972) Concordance
=================================================================================

.. enunciation::

   Between 1965 and 1972, György Kepes edited seven landmark interdisciplinary anthologies
   for George Braziller—the six-volume *Vision + Value* series (1965–1966) followed by
   *Arts of the Environment* (1972)—uniting over one hundred mathematicians, physicists,
   biologists, architects, composers, and visual artists. Because all seven volumes remain
   under active copyright (US 2060–2067; EU 2072–2093+), this entry furnishes a strictly
   bibliographic, copyright-clean concordance linking their key mathematical essays to
   executable exact symbolic models across GEOMETOR.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-07``
   * - **Primary Series**
     - :ref:`cite-kepes-1965-education`, :ref:`cite-kepes-1965-structure`, :ref:`cite-kepes-1965-motion`, :ref:`cite-kepes-1966-module`, :ref:`cite-kepes-1966-object`, :ref:`cite-kepes-1966-sign`, :ref:`cite-kepes-1972-environment`
   * - **Machine-Readable Registry**
     - ``resources/concordance.json`` & ``resources/citations.json``
   * - **Copyright Policy**
     - Strictly bibliographic metadata and original mathematical cross-references; zero quoted prose or scanned plates

Seven-Volume Braziller Series Overview (1965–1972)
--------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 12 24 10 28 26

   * - Volume
     - Title (George Braziller, NY)
     - Year
     - Representative Mathematical / Visual Contributors
     - GEOMETOR Exact Symbolic & PD Bridges
   * - **Vol. 1**
     - *Education of Vision* (:ref:`cite-kepes-1965-education`)
     - 1965
     - :ref:`person-arnheim`, Johannes Itten, Tomás Maldonado & Gui Bonsiepe, Gerald Holton, Anton Ehrenzweig, Wolfgang Metzger
     - :ref:`kepes-01`, :ref:`kepes-08`; `geometor/byrne <https://geometor.github.io/byrne/>`_, `geometor/durer <https://geometor.github.io/durer/>`_
   * - **Vol. 2**
     - *Structure in Art and in Science* (:ref:`cite-kepes-1965-structure`)
     - 1965
     - :ref:`person-whyte`, :ref:`person-smith`, :ref:`person-fuller`, Eduard F. Sekler, Pier Luigi Nervi, Jacob Bronowski, Max Bill
     - :ref:`kepes-03`, :ref:`kepes-06`; `geometor/polyhedra <https://geometor.github.io/polyhedra/>`_, `geometor/kepler <https://geometor.github.io/kepler/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_
   * - **Vol. 3**
     - *The Nature and Art of Motion* (:ref:`cite-kepes-1965-motion`)
     - 1965
     - Gerald Holton, James S. Ackerman, Gillo Dorfles, Hans Richter, George Rickey, Stanley William Hayter, Karl Gerstner
     - :ref:`kepes-05`, :ref:`kepes-08`; `geometor/wildberger <https://geometor.github.io/wildberger/>`_, `geometor/turing <https://geometor.github.io/turing/>`_
   * - **Vol. 4**
     - *Module, Proportion, Symmetry, Rhythm* (:ref:`cite-kepes-1966-module`)
     - 1966
     - Philip Morrison, :ref:`person-ulam`, :ref:`person-loeb`, C. H. Waddington, Ezra D. Ehrenkrantz, :ref:`person-lohse`, Anthony Hill, François Molnar, :ref:`person-lendvai`, John Cage
     - :ref:`kepes-02`, :ref:`kepes-03`, :ref:`kepes-04`, :ref:`kepes-05`; `geometor/hambidge <https://geometor.github.io/hambidge/>`_, `geometor/pacioli <https://geometor.github.io/pacioli/>`_, `geometor/kayser <https://geometor.github.io/kayser/>`_, `geometor/phyllotaxis <https://geometor.github.io/phyllotaxis/>`_
   * - **Vol. 5**
     - *The Man-Made Object* (:ref:`cite-kepes-1966-object`)
     - 1966
     - Gillo Dorfles, Marcel Breuer, Christopher Alexander, Dore Ashton, Jean Hélion, Leo Lionni
     - :ref:`kepes-08`; `geometor/trees <https://geometor.github.io/trees/>`_, `geometor/durer <https://geometor.github.io/durer/>`_
   * - **Vol. 6**
     - *Sign, Image, Symbol* (:ref:`cite-kepes-1966-sign`)
     - 1966
     - Lawrence K. Frank, Rudolf Modley, S. I. Hayakawa, Sigfried Giedion, Paul Rand, Saul Bass, Ad Reinhardt
     - :ref:`kepes-08`; `geometor/byrne <https://geometor.github.io/byrne/>`_, `geometor/explorer <https://geometor.github.io/explorer/>`_
   * - **Vol. 7**
     - *Arts of the Environment* (:ref:`cite-kepes-1972-environment`)
     - 1972
     - :ref:`person-kepes`, Erik H. Erikson, Kevin Lynch, Edward T. Hall, René Dubos, Jay W. Forrester, :ref:`person-piene`, Pulsa Group, Robert Smithson
     - :ref:`kepes-08`; `geometor/haeckel <https://geometor.github.io/haeckel/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_

Detailed Mathematical Essay Concordance (*Module, Proportion, Symmetry, Rhythm*, 1966)
--------------------------------------------------------------------------------------

Volume 4 (*Module, Proportion, Symmetry, Rhythm*, :ref:`cite-kepes-1966-module`) forms
the exact mathematical hub of the *Vision + Value* project. The table below maps its
principal mathematical essays directly to executable ``geometor.kepes`` validators and
historical public-domain GEOMETOR witnesses:

.. list-table::
   :header-rows: 1
   :widths: 20 26 26 28

   * - Contributor
     - Essay Topic (1966)
     - Executable ``geometor.kepes`` Engine
     - Historical PD / Sister Witness
   * - :ref:`person-ulam`
     - Recursive cellular growth patterns on discrete lattices
     - :mod:`geometor.kepes.growth` (:ref:`kepes-04`)
     - `geometor/turing <https://geometor.github.io/turing/>`_, `geometor/trees <https://geometor.github.io/trees/>`_
   * - :ref:`person-loeb`
     - Crystal architecture, topological valency, and coordination
     - :mod:`geometor.kepes.symmetry` (:ref:`kepes-03`)
     - `geometor/kepler <https://geometor.github.io/kepler/>`_, `geometor/polyhedra <https://geometor.github.io/polyhedra/>`_
   * - :ref:`person-lohse`
     - Standardized modular serial and cyclic progressions
     - :func:`~geometor.kepes.equilibrium.lohse_modular_progression` (:ref:`kepes-02`)
     - `geometor/durer <https://geometor.github.io/durer/>`_, `geometor/byrne <https://geometor.github.io/byrne/>`_
   * - :ref:`person-lendvai`
     - Golden-section and Fibonacci axial duality in Bartók
     - :func:`~geometor.kepes.equilibrium.lendvai_golden_axis` (:ref:`kepes-02`)
     - `geometor/pacioli <https://geometor.github.io/pacioli/>`_, `geometor/kayser <https://geometor.github.io/kayser/>`_, `geometor/phyllotaxis <https://geometor.github.io/phyllotaxis/>`_
   * - :ref:`person-fuller` & :ref:`person-smith` (Vol. 2)
     - Polyhedral trusses, geodesic spheres, and grain-boundary topology
     - :func:`~geometor.kepes.symmetry.loeb_valency_invariants` (:ref:`kepes-03`)
     - `geometor/polyhedra <https://geometor.github.io/polyhedra/>`_, `geometor/haeckel <https://geometor.github.io/haeckel/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_

Precursor Anthologies and Archival Trails
-----------------------------------------

Preceding the Braziller volumes, Kepes's *Language of Vision* (:ref:`cite-kepes-1944`),
*The New Landscape in Art and Science* (:ref:`cite-kepes-1956`), and *The Visual Arts
Today* (:ref:`cite-kepes-1960`) progressively expanded the circle of collaborating
mathematicians and scientists. Researchers consulting the original correspondence,
manuscript proofs, and unpublished editorial notes for the *Vision + Value* series can
locate primary institutional holdings via :ref:`source-mit-cavs-archives` (MIT `MC-0773`)
and :ref:`source-smithsonian-aaa-kepes` (Smithsonian AAA Finding Aid 725 and Stanford
`M1796`).
